# Modelo integrado MEX Capital — BP / DRE / Balanço / DFC / CAPEX / Dívida
**Versão 0.1.0 | Planejamento em reais constantes de 2026**

## Escopo
Este repositório contém o motor inicial de um modelo de planejamento integrado de três demonstrações. Não é sistema contábil, razão, demonstração IFRS emitida ou auditoria. O modelo não cria saldos ou drivers ausentes: sem balanço de abertura e premissas anuais, retorna `UNVERIFIED_INPUTS_INCOMPLETE` e não calcula demonstrações.

## Arquivos
- `assumptions.json`: âncoras históricas, envelope CAPEX, mix ilustrativo e espaços para balanço/drivers.
- `model.py`: motor transparente (Python padrão) para DRE, FCFF, DFC e balanço simplificado.
- `test_model.py`: testes de interpolação, bloqueio de inputs incompletos e reconciliação do balanço.
- `MODEL_SPEC.md`: este contrato de cálculo.

## Âncoras históricas preservadas
Receita: 2030 R$250m; 2035 R$1,3bn; 2045 R$7bn; 2076 R$75bn.
EBITDA: 2030 R$10m; 2035 R$195m; 2045 R$1,4bn; 2076 R$21,8bn.
FCF histórico indicativo: 2030 -R$130m; 2035 -R$150m; 2045 R$100m; 2055 R$1,1bn; 2065 R$2,9bn; 2076 R$5,5bn.
Os números são hipóteses de BP recuperadas do histórico, não realizados nem auditados. Receita pode ser interpolada geometricamente entre âncoras apenas como cenário matemático; anos antes da primeira âncora exigem input explícito.

## Drivers anuais obrigatórios
Para cada ano:
- revenue, ebitda_margin;
- da, amortization;
- capex_ppe, capex_intangibles;
- change_nwc;
- interest_rate, tax_rate;
- debt_draw, debt_repayment;
- equity_injection, dividends.

Balanço de abertura obrigatório: cash, net_working_capital, ppe, intangibles, debt, other_liabilities, share_capital, retained_earnings. A soma de ativos deve ser igual a passivos + PL. A diferença não deve ser plugada em lucros acumulados.

## Fórmulas centrais
- EBITDA = Receita × margem EBITDA.
- EBIT = EBITDA − depreciação − amortização.
- Juros = dívida média do período × taxa de juros.
- EBT = EBIT − juros.
- Imposto de renda modelado = max(EBT, 0) × taxa informada.
- Lucro líquido = EBT − imposto.
- FCFF = EBIT − imposto operacional simplificado + D&A − CAPEX PPE − CAPEX intangível − variação NWC.
- CFO = lucro líquido + D&A − variação NWC.
- CFI = −CAPEX PPE − CAPEX intangível.
- CFF = captação de dívida − amortização de principal + aporte de equity − dividendos.
- Caixa final = caixa inicial + CFO + CFI + CFF.
- PPE final = PPE inicial + CAPEX PPE − depreciação.
- Intangível final = intangível inicial + CAPEX intangível − amortização.
- Dívida final = dívida inicial + captação − amortização.
- PL final = capital social final + lucros acumulados finais.

## Limitações explícitas
O primeiro motor agrega capital de giro líquido e outros passivos e não substitui subledger. Não modela ainda leases IFRS 16, impairment, provisões, impostos diferidos, juros capitalizados, hedge, FX, minoritários, aquisições, subvenções, ativo/descomissionamento, waterfall de project finance, covenants ou consolidação/eliminações. D&A e amortização são inputs do usuário; regras de capitalização e vida útil precisam de política contábil aprovada. O imposto é simplificado e não substitui cálculo fiscal. O FCFF não deve ser confundido com caixa livre ao acionista.

## Como executar
```bash
python3 model.py --input assumptions.json --output model-output.json
python3 -m unittest -v
```
Com o arquivo-base sem dados de abertura/drivers, a execução deve falhar fechada (exit code 2) e listar os campos ausentes. Isso é comportamento intencional.

## Próxima iteração
1. Importar saldos de abertura e balancetes por entidade, conciliados.
2. Criar drivers operacionais por BU/projeto e cronograma mensal.
3. Separar NWC em contas a receber, estoques, fornecedores e outros.
4. Implementar leases, tributos diferidos, dívida por instrumento, SPE/project finance, FX e consolidação.
5. Adicionar cenários downside/base/upside, valuation DCF/SOTP e checks automatizados.
6. Ligar dados comerciais/contratuais ao backlog, sem reconhecer pipeline como receita.
