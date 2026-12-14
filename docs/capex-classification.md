# Política de classificação de CAPEX e gates — MEX Capital

**Data de referência:** 2026-12-14  
**Status:** política de controle proposta; CAPEX por projeto ainda não consolidado.

## Classificação por volume

| CAPEX total do projeto (BRL) | Classe interna |
|---:|---|
| até R$ 10 milhões | SMALL |
| acima de R$ 10m até R$ 50m | MEDIUM |
| acima de R$ 50m até R$ 250m | LARGE |
| acima de R$ 250m | STRATEGIC |
| sem estimativa aprovada e rastreável | UNVERIFIED |

São bandas internas de triagem de portfólio, não classes AACE nem exigências IFRS. A classe deve ser calculada por ativo/projeto e por perímetro aprovado, nunca pelo saldo consolidado sem alocação e sem eliminação de dupla contagem.

## Posição atual

O envelope de **R$ 500–900 milhões para 2026–2030** registrado em `docs/capital-plan.md` é cenário bruto ilustrativo. Não é orçamento aprovado, captação, valuation ou necessidade de caixa validada. Como envelope de cenário, seu porte indicativo seria **STRATEGIC**; isso não classifica nenhum projeto individual e não altera o CAPEX por repo, que permanece **UNVERIFIED** até reconciliação projeto a projeto.

CAPEX registrado no manifesto do CI: `governance/fel-capex.json`. Valor de projeto nulo enquanto não houver baseline aprovado.

## Gates corporativos

- Portfolio baseline: perímetro, owners, moeda, data-base e prevenção de dupla contagem.
- FEL-1: screening de escopo, alternativas e ordem de grandeza.
- FEL-2: engenharia e estimativa com base, riscos e contingência.
- FEL-3: definição, estimativa validada, cronograma, modelo financeiro e fontes.
- Investment approval: decisão documentada por autoridade humana.
- Disbursement control: desembolso por marcos, medição e reconciliação.

Status aceitos: PASS, FAIL, UNVERIFIED. Ausência de evidência = UNVERIFIED; CI bloqueia gates não comprovados. PASS exige referência de evidência. Aprovação de investimento e liberação de desembolso exigem aprovador humano e referência formal da decisão.

## Verificador

`.github/workflows/fel-capex-gates.yml` executa `scripts/verify_fel_capex.py` em PR, push relevante e execução manual. O verificador usa somente Python padrão, sem instalar binário de terceiros.

## Responsabilidades e limites

MEX Capital mantém política, consolidação e controles financeiros. Cada repo de ativo mantém seu próprio CAPEX, premissas e evidências. O verificador automatiza consistência documental; não faz engenharia de custos, auditoria, due diligence, aprovação de investimento ou certificação IFRS.
