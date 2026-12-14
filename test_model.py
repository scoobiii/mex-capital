import unittest
from model import interpolate_anchors, build

class ModelTests(unittest.TestCase):
    def test_geometric_interpolation(self):
        out=interpolate_anchors({"2030":250,"2035":1300},[2030,2032,2035])
        self.assertEqual(out[2030],250)
        self.assertEqual(out[2035],1300)
        self.assertGreater(out[2032],250)
        self.assertLess(out[2032],1300)

    def test_incomplete_inputs_fail_closed(self):
        out=build({"forecast_start":2026,"forecast_end":2026})
        self.assertEqual(out["status"],"UNVERIFIED_INPUTS_INCOMPLETE")
        self.assertTrue(out["errors"])

    def test_three_statement_reconciliation(self):
        data={
          "forecast_start":2026,"forecast_end":2026,"currency":"BRL","price_basis":"constant_2026",
          "opening_balance_2026_01_01":{
            "cash":100,"net_working_capital":20,"ppe":100,"intangibles":10,
            "debt":50,"other_liabilities":10,"share_capital":100,"retained_earnings":70
          },
          "annual_drivers":{"2026":{
            "revenue":200,"ebitda_margin":0.2,"da":5,"amortization":1,
            "capex_ppe":10,"capex_intangibles":2,"change_nwc":3,
            "interest_rate":0.1,"tax_rate":0.25,"debt_draw":5,
            "debt_repayment":2,"equity_injection":0,"dividends":0
          }}
        }
        out=build(data)
        self.assertEqual(out["status"],"CALCULATED_MODEL_NOT_AUDITED")
        self.assertTrue(out["checks"]["all_balance_sheets_balance"])
        self.assertAlmostEqual(out["rows"][0]["balance_check"],0,places=7)

if __name__=="__main__": unittest.main()
