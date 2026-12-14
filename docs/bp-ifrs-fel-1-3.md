# BP integrado IFRS — pacote de trabalho por FEL 1–3

**Entidade/perímetro:** MEX Group e SPEs/projetos, a confirmar por estrutura jurídica.  
**Status:** estrutura de modelo e requisitos; saldos reais, forecasts, valuation, covenants e compliance IFRS ainda dependem de dados primários e validação profissional.  
**Data:** 14/12/2026.

## 1. Objetivo e princípios
Produzir BP (balanço patrimonial) integrado à DRE e DFC para suportar decisão de investimento e financiamento em cada gate FEL. Separar claramente:
1. histórico contábil fechado;
2. orçamento/forecast gerencial;
3. pro forma de transação;
4. cenário de financiamento ainda não contratado.

Não fabricar saldos, contratos, receita, CAPEX, dívida, valuation ou funding commitments. Campo sem evidência = UNVERIFIED.

## 2. Arquitetura do modelo
### Módulos
- Perímetro societário: holding, controladas, coligadas, SPEs, participações e eliminações.
- Premissas operacionais: capacidade, ramp-up, disponibilidade, produção, preço, contratos, OPEX, pessoal, manutenção e capital de giro.
- CAPEX: orçamento por WBS/conta, contingência, cronograma de desembolso, comissionamento e capitalização.
- Receita/custos: reconhecimento conforme obrigações de desempenho e contratos; separar receita contratada, provável e upside.
- Capital de giro: DSO, DIO, DPO, impostos, adiantamentos e sazonalidade.
- Dívida: principal, juros, fees, cronograma, moeda/indexador, garantias, covenants e classificação corrente/não corrente.
- Tributos: correntes, diferidos, prejuízos fiscais e diferenças temporárias.
- Ativos: imobilizado, intangível, direito de uso, impairment e ativos em construção.
- Caixa: saldo mínimo, fontes e usos, waterfall, reservas e restrições.
- Consolidação: moeda funcional/apresentação, partes relacionadas, NCI e eliminações.

### Saídas obrigatórias
- BP projetado anual e trimestral; DRE; DFC indireta e direta quando útil.
- Fontes e usos por projeto e consolidado.
- CAPEX/OPEX e curva S; dívida e serviço da dívida; DSCR/LLCR quando aplicáveis.
- Break-even, NPV/VPL, IRR/TIR, payback e sensibilidades com taxa de desconto e premissas explícitas.
- Reconciliação de saldos, testes de integridade e ponte forecast vs. realizado.

## 3. Mapa de contas BP
| Grupo | Rubricas mínimas | Drivers/controles |
|---|---|---|
| Ativo circulante | Caixa livre/restrito, recebíveis, estoques, tributos recuperáveis, adiantamentos | DSO/DIO, aging, restrições e impairment |
| Ativo não circulante | Imobilizado em curso/operacional, intangível, direito de uso, impostos diferidos, investimentos | CAPEX, data disponível para uso, depreciação, amortização, impairment |
| Passivo circulante | Fornecedores, folha, tributos, dívida/juros correntes, arrendamentos, provisões | DPO, vencimentos, liquidação esperada |
| Passivo não circulante | Dívida, arrendamentos, provisões, impostos diferidos e outras obrigações | Cronograma contratual, covenants, desconto e classificação |
| Patrimônio líquido | Capital, reservas, lucros/prejuízos acumulados, ajustes e NCI | Atas, integralização, resultado e consolidação |

## 4. IFRS/CPC — checklist de julgamento
- IAS 1 e IFRS 18: apresentação, classificação, materialidade, continuidade operacional e divulgações; IFRS 18 tem vigência internacional para períodos anuais iniciados em/apos 01/01/2027, sujeita à adoção local.
- IAS 7: classificação e reconciliação de fluxos operacionais, investimento e financiamento.
- IFRS 9/IFRS 7: reconhecimento, mensuração, ECL, classificação de dívida, derivativos, hedge accounting e risco de liquidez/crédito/mercado.
- IAS 12: imposto corrente/diferido e recuperabilidade de ativos fiscais.
- IAS 16/IAS 36: reconhecimento do imobilizado, custos diretamente atribuíveis, depreciação a partir de disponível para uso, impairment e UGC.
- IAS 20: subvenções governamentais; reconhecimento condicionado a segurança razoável de cumprimento/recebimento e política consistente.
- IAS 23: capitalização de custos de empréstimos de ativo qualificável, quando critérios atendidos.
- IAS 37: provisões, contingências, descomissionamento e obrigações presentes.
- IFRS 15: contratos com clientes, obrigação de desempenho, preço variável, principal/agente e reconhecimento ao longo do tempo/ponto no tempo.
- IFRS 16: arrendamentos, passivo e ativo de direito de uso.
- IFRS 10/IFRS 12: controle, consolidação, NCI e divulgações de participações.
- IFRS S1/S2: somente quando aplicável por regra local, status de emissor, escopo e período de reporte.

A matriz definitiva deve mapear CPCs correlatos e normas locais vigentes, contratos e fatos específicos. Parecer contábil/auditoria é gate obrigatório antes de qualquer declaração de conformidade.

## 5. Conteúdo por FEL
### FEL 1 — triagem do business case
**Pergunta de decisão:** a oportunidade merece gastar para desenvolver alternativas?
- Perímetro preliminar e sponsor; problema, mercado, clientes e tese de valor.
- 2–3 alternativas tecnológicas/comerciais; capacidade e localização indicativas.
- CAPEX/OPEX paramétricos, contingência conceitual, cronograma macro e capital de giro de ordem de grandeza.
- BP simplificado com balanço de abertura, fontes e usos indicativos, DRE/DFC de alto nível.
- Cenários downside/base/upside; riscos, licenças e stakeholders.
- Mapa de funding: equity sponsor, parceiro, linhas públicas/privadas potencialmente elegíveis; status apenas SCREENING.
- Entregáveis: opportunity brief, assumptions register, market note, estimate basis, risk register, preliminary model e Gate 1 pack.
**Gate 1:** GO / HOLD / RECYCLE / KILL; autorizar somente orçamento da próxima fase.

### FEL 2 — seleção/pré-viabilidade
**Pergunta de decisão:** qual alternativa deve avançar e sob quais condições?
- Engenharia conceitual, escopo/WBS, capacidade e localização selecionadas.
- Estimativa CAPEX/OPEX refinada, cronograma integrado, estratégia de contratação e contingência.
- Modelo integrado BP/DRE/DFC, capital de giro, impostos, estrutura societária e cenários.
- Testes de estresse: atraso, sobrecusto, volume/preço, juros, câmbio e ramp-up.
- Term sheets indicativas, consulta a financiadores, avaliação de garantias, covenants, contrapartida e elegibilidade.
- Pré-análise ESG/HSE, licenças, conexão/infraestrutura, terras e cadeia de suprimentos.
- Entregáveis: option selection, scope definition, estimate basis, schedule basis, risk quantification, model v2, funding longlist/shortlist e Gate 2 pack.
**Gate 2:** selecionar alternativa e aprovar verba limitada para definição; propostas e term sheets não são funding committed.

### FEL 3 — definição/viabilidade para decisão de investimento
**Pergunta de decisão:** o projeto está suficientemente definido para decisão final e eventual financial close?
- Definição técnica/engenharia básica adequada ao projeto; WBS, cronograma, contratos e estratégia EPC/O&M.
- CAPEX/OPEX e contingência com base de estimativa, riscos quantificados e cronograma de desembolso.
- Modelo integrado v3 auditável/revisável; fontes e usos; estrutura de capital; impostos; seguros; reservas; DSCR/LLCR quando aplicável.
- Due diligence técnica, comercial, jurídica, tributária, regulatória, ambiental/social e financeira.
- Funding plan por fonte com evidência: aprovado, contratado, condições precedentes, disponibilidade e desembolso. Identificar gap não financiado.
- Minutas/contratos, garantias, covenants, intercreditor e waterfall; pareceres e aprovações do conselho/comitê.
- Entregáveis: basis of design, execution plan, cost/schedule risk analysis, model v3, financing term sheet/commitment evidence, diligence reports, conditions precedent register e Gate 3 decision pack.
**Gate 3:** aprovar, condicionar, reciclar ou cancelar. Autorização de execução e contratação depende da alçada competente e dos documentos assinados; FEL 3 não significa automaticamente financiamento fechado.

## 6. Fontes de fomento e capital — matriz de elegibilidade
| Fonte/instrumento | Uso típico a investigar | Evidência antes de incluir como fonte do BP |
|---|---|---|
| BNDES (Finem/Finame/Fundo Clima, conforme produto) | infraestrutura, energia, máquinas, eficiência/transição | enquadramento, agente, análise de crédito, condições e contrato |
| Finep reembolsável/FNDCT | inovação e desenvolvimento tecnológico empresarial | chamada/produto vigente, elegibilidade, contrapartida, aprovação e contrato |
| Finep não reembolsável/subvenção | ICTs, cooperação ICT-empresa e chamadas específicas | edital, proponente elegível, plano de trabalho, aprovação e termo |
| EMBRAPII | P&D cooperativo com Unidade EMBRAPII | escopo tecnológico, unidade, orçamento, contrapartida e instrumento |
| Fundos regionais (FNE/FNO/FCO) | projetos conforme área geográfica, setor e porte | localização, elegibilidade, agente, aprovação e contratação |
| Bancos comerciais/mercado de capitais | dívida corporativa, project finance, debêntures | crédito aprovado, documentos de emissão/financiamento e condições |
| Equity/parceiro industrial | capital de risco, JV, participação estratégica | diligência, valuation aprovado, subscrição e integralização |
| Leasing/vendor finance/recebíveis/offtake | equipamentos, cadeia de suprimentos e contratos | contrato vinculante, contraparte, garantias e condições precedentes |

**Classificação de status:** SCREENING → CONTACTED → APPLICATION → APPROVED (não desembolsado) → CONTRACTED → AVAILABLE (condições precedentes cumpridas) → DISBURSED. Somente CONTRACTED/AVAILABLE/DISBURSED entram como fonte firme, e mesmo assim respeitando restrições e datas. Subvenções e incentivos nunca devem ser reconhecidos contabilmente apenas porque foram incluídos no pipeline.

## 7. Critérios de qualidade e revisão independente
- Fonte, data, unidade, moeda, nominal/real, owner, reviewer e approver para cada premissa material.
- Modelo com fórmulas abertas, controle de versão, sem hardcodes ocultos e sem links externos não controlados.
- Testes de balanço, caixa, dívida, CAPEX, impostos, circularidade, sinais e cenários.
- Sensibilidades e stress tests independentes; comparação entre modelo e orçamento.
- Revisão em estilo de due diligence Big Four: integridade, rastreabilidade, consistência, materialidade, julgamento contábil, controles, disclosure e evidência. Não implica auditoria, asseguração ou endosso de qualquer firma.
- Aprovação final por CFO/controller, jurídico, engenharia, risco e órgão competente.

## 8. Dados pendentes para transformar o template em BP quantitativo
Perímetro jurídico e organograma; balancetes/DFs; extratos de dívida; contratos de receita e fornecedores; CAPEX por WBS; OPEX/headcount; impostos; cronograma; licenças; garantias; cap table; atas; premissas macro; cartas/contratos de financiamento. Sem esses insumos, números e estágio de maturidade permanecem UNVERIFIED.

## Referências normativas e de processo
- IFRS Foundation — IAS 1: https://www.ifrs.org/issued-standards/list-of-standards/ias-1-presentation-of-financial-statements/
- IFRS Foundation — standards e materiais de implementação: https://www.ifrs.org/supporting-implementation/supporting-materials-by-ifrs-standards/
- AACE International — CE 21-07, maturidade de estimativas e FEL: https://web.aacei.org/docs/default-source/default-document-library/ce21-07.pdf
- Banco Mundial — capital project cycle/FEL: https://documents1.worldbank.org/curated/en/427821475040887274/pdf/108544-v1-WP-P157639-PUBLIC-01-PIM-KRG-Framework-Final-15-May-2016.pdf
- BNDES — linhas públicas e instrumentos (verificar condições atuais): https://web.bndes.gov.br/
- Finep — condições operacionais de financiamento reembolsável: https://www.finep.gov.br/documents/20117/225143/2026-06-09%2B-%2BCondicoesOperacionais.pdf
- Finep — não reembolsável a ICTs: https://www.finep.gov.br/area-para-clientes-externo/financiamento-nao-reembolsavel
- CVM — Formulário de Referência e dados: https://dados.cvm.gov.br/dataset/cia_aberta-doc-fre
