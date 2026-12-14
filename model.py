#!/usr/bin/env python3
"""Transparent MEX planning model. Standard library only; no accounting ledger claim."""
from __future__ import annotations
import argparse, json, math
from pathlib import Path

REQUIRED_OPENING = ["cash", "net_working_capital", "ppe", "intangibles",
                    "debt", "other_liabilities", "share_capital", "retained_earnings"]
REQUIRED_DRIVERS = ["revenue", "ebitda_margin", "da", "amortization", "capex_ppe",
                    "capex_intangibles", "change_nwc", "interest_rate", "tax_rate",
                    "debt_draw", "debt_repayment", "equity_injection", "dividends"]

def interpolate_anchors(anchors: dict[str, float], years: list[int]) -> dict[int, float]:
    """Geometric interpolation between positive revenue anchors; linear for signed values."""
    points = sorted((int(y), float(v)) for y, v in anchors.items())
    out = {}
    for year in years:
        if year in dict(points):
            out[year] = dict(points)[year]
            continue
        left = [p for p in points if p[0] < year]
        right = [p for p in points if p[0] > year]
        if not left or not right:
            continue
        y0, v0 = left[-1]; y1, v1 = right[0]
        t = (year-y0)/(y1-y0)
        if v0 > 0 and v1 > 0:
            out[year] = v0 * ((v1/v0) ** t)
        else:
            out[year] = v0 + (v1-v0)*t
    return out

def validate(data: dict) -> list[str]:
    errors = []
    opening = data.get("opening_balance_2026_01_01")
    if not isinstance(opening, dict):
        errors.append("opening_balance_2026_01_01 is missing; no balance sheet can be produced.")
    else:
        for k in REQUIRED_OPENING:
            if k not in opening or opening[k] is None:
                errors.append(f"opening balance missing: {k}")
        if not any(k in opening for k in REQUIRED_OPENING):
            errors.append("opening balance contains no usable balances.")
    drivers = data.get("annual_drivers") or {}
    for year in range(int(data["forecast_start"]), int(data["forecast_end"])+1):
        row = drivers.get(str(year))
        if not isinstance(row, dict):
            errors.append(f"{year}: annual driver row missing")
            continue
        for k in REQUIRED_DRIVERS:
            if k not in row or row[k] is None:
                errors.append(f"{year}: driver missing: {k}")
    return errors

def build(data: dict) -> dict:
    errors = validate(data)
    if errors:
        return {"status":"UNVERIFIED_INPUTS_INCOMPLETE", "errors":errors,
                "message":"No statements calculated. Supply opening balances and annual drivers; do not replace missing values with zero."}
    opening = data["opening_balance_2026_01_01"]
    years = range(int(data["forecast_start"]), int(data["forecast_end"])+1)
    cash = float(opening["cash"]); nwc = float(opening["net_working_capital"])
    ppe = float(opening["ppe"]); intangible = float(opening["intangibles"])
    debt = float(opening["debt"]); other_liab = float(opening["other_liabilities"])
    share_cap = float(opening["share_capital"]); retained = float(opening["retained_earnings"])
    rows = []
    for year in years:
        d = data["annual_drivers"][str(year)]
        revenue = float(d["revenue"]); margin = float(d["ebitda_margin"])
        ebitda = revenue * margin
        da = float(d["da"]); amort = float(d["amortization"])
        ebit = ebitda - da - amort
        capex_ppe = float(d["capex_ppe"]); capex_int = float(d["capex_intangibles"])
        delta_nwc = float(d["change_nwc"])
        draw = float(d["debt_draw"]); repayment = float(d["debt_repayment"])
        equity = float(d["equity_injection"]); dividends = float(d["dividends"])
        if any(x < 0 for x in [revenue, da, amort, capex_ppe, capex_int, draw, repayment, equity, dividends]):
            raise ValueError(f"{year}: non-negative driver supplied as negative")
        if not 0 <= margin <= 1 or not 0 <= float(d["tax_rate"]) <= 1 or float(d["interest_rate"]) < 0:
            raise ValueError(f"{year}: invalid margin/tax/interest rate")
        avg_debt = (debt + debt + draw - repayment) / 2
        interest = avg_debt * float(d["interest_rate"])
        ebt = ebit - interest
        tax_expense = max(0.0, ebt) * float(d["tax_rate"])
        net_income = ebt - tax_expense
        da_total = da + amort
        fcff = ebit - max(0.0, ebit) * float(d["tax_rate"]) + da_total - capex_ppe - capex_int - delta_nwc
        cfo = net_income + da_total - delta_nwc
        cfi = -capex_ppe - capex_int
        cff = draw - repayment + equity - dividends
        net_change_cash = cfo + cfi + cff
        cash_close = cash + net_change_cash
        nwc_close = nwc + delta_nwc
        ppe_close = ppe + capex_ppe - da
        int_close = intangible + capex_int - amort
        debt_close = debt + draw - repayment
        share_close = share_cap + equity
        retained_close = retained + net_income - dividends
        assets = cash_close + nwc_close + ppe_close + int_close
        liabilities_equity = debt_close + other_liab + share_close + retained_close
        check = assets - liabilities_equity
        rows.append({
            "year":year,"revenue":revenue,"ebitda":ebitda,"ebitda_margin":margin,
            "da":da,"amortization":amort,"ebit":ebit,"interest":interest,
            "ebt":ebt,"income_tax":tax_expense,"net_income":net_income,
            "fcff":fcff,"cfo":cfo,"cfi":cfi,"cff":cff,
            "cash_open":cash,"cash_close":cash_close,"net_working_capital_close":nwc_close,
            "ppe_close":ppe_close,"intangibles_close":int_close,"debt_close":debt_close,
            "share_capital_close":share_close,"retained_earnings_close":retained_close,
            "total_assets":assets,"liabilities_plus_equity":liabilities_equity,
            "balance_check":check
        })
        cash,nwc,ppe,intangible,debt,share_cap,retained = (
            cash_close,nwc_close,ppe_close,int_close,debt_close,share_close,retained_close)
    return {"status":"CALCULATED_MODEL_NOT_AUDITED","currency":data.get("currency","BRL"),
            "price_basis":data.get("price_basis"),"rows":rows,
            "checks":{"balance_sheet_max_abs_difference":max(abs(r["balance_check"]) for r in rows),
                      "all_balance_sheets_balance":all(math.isclose(r["balance_check"],0,abs_tol=0.01) for r in rows)}}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input",default="assumptions.json")
    p.add_argument("--output",default="model-output.json")
    args=p.parse_args()
    data=json.loads(Path(args.input).read_text())
    result=build(data)
    Path(args.output).write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps({"status":result["status"],"errors":len(result.get("errors",[])),
                      "rows":len(result.get("rows",[]))},ensure_ascii=False))
    if result["status"]=="UNVERIFIED_INPUTS_INCOMPLETE":
        raise SystemExit(2)
if __name__=="__main__": main()
