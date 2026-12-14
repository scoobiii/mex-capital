# Guia de preenchimento dos inputs financeiros

## Regra de ouro
Não preencher campos ausentes com zero. Usar `null` até obter fonte. Zero só é válido quando comprovadamente zero e documentado. Cada dado precisa ter entidade, data-base, moeda, documento-fonte, preparador e revisor.

## Arquivos-template
- `input_templates/opening_balance.json`: saldos na data de abertura.
- `input_templates/annual_drivers_2026_2076.json`: drivers anuais por ano.

Copiar os campos para `assumptions.json` após validação, sem sobrescrever os arquivos-template originais.

## Fontes mínimas
| Campo | Evidência |
|---|---|
| Caixa | extrato e conciliação bancária |
| NWC | contas a receber, estoques, fornecedores e outros ativos/passivos operacionais reconciliados |
| PPE/intangíveis | cadastro patrimonial, notas, contratos, aceite e política de capitalização |
| Dívida | contrato, extrato, cronograma, taxas, garantias e covenants |
| Capital/PL | atos societários, comprovantes de aporte e razão |
| Receita/margem | contrato, política de reconhecimento, orçamento aprovado e driver de volume/preço |
| D&A/amortização | cadastro de ativos, vidas úteis e política contábil |
| CAPEX | FEL, pacote de trabalho, cotação, cronograma e aprovação |
| Variação NWC | forecast de giro por conta e BU |
| Taxa de juros | instrumento de dívida e curva de indexador |
| Taxa tributária | parecer/planejamento tributário revisado |
| Captação/repagamento/equity/dividendos | contratos, atas e cronogramas aprovados |

## Uso
O primeiro motor recebe um balanço agregado e drivers consolidados. A próxima versão deve separar por entidade, BU e projeto, depois consolidar com eliminação intragrupo. Não somar receita intercompany ao consolidado. Não incluir pipeline CRM em receita.
