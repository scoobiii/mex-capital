# MEX Group — FEL Project Portfolio & Backlog
**Versão:** 0.1.0-draft | **Status:** carteira de desenvolvimento; sem FID, contratos ou backlog comercial confirmado.

## 1. Definições obrigatórias
- **Backlog contratado:** valor executável de contrato assinado, líquido de cancelamentos, sujeito a critérios de reconhecimento e atualização.
- **Pedidos/awards:** adjudicação formal ainda sujeita a condições; reportar separado.
- **Propostas:** proposta enviada, prazo/valor/validade e probabilidade fundamentada; não é receita contratada.
- **Pipeline:** oportunidade CRM em estágio definido; não é backlog.
- **TAM/SAM/SOM:** mercado estimado; não pode ser somado a pipeline ou backlog.
- **CAPEX:** desembolso de investimento; não é valor do projeto nem receita.
Toda oportunidade tem ID único, cliente/contraparte identificada em ambiente restrito, dono, fonte, data, valor, moeda, escopo, estágio, probabilidade, próximo marco, prazo, risco e evidência.

## 2. FEL / investment gates
| Gate | Definição | Evidência mínima | Autoridade |
|---|---|---|---|
| G0 | Originação | hipótese, sponsor, cliente/mercado, fit estratégico | líder BU |
| G1 | FEL-1 | escopo, alternativas, premissas, riscos, classe de estimativa, cronograma | steering committee |
| G2 | FEL-2/validação | engenharia conceitual, testes, propostas, demanda e contratos potenciais | BU + técnico + comercial |
| G3 | FEL-3/estruturação | engenharia básica, CAPEX/OPEX, licenças, modelo integrado, funding, contratos, seguros | MEX Capital + responsáveis |
| G4 | FID | decisão formal, alçada, orçamento, condições precedentes, financiamento comprometido | órgão competente |
| G5 | Execução/closeout | medição, desembolso por marcos, change control, comissionamento, aceite e lições | diretor do projeto + controle independente |

FEL não é uma certificação. Classe de estimativa deve declarar método, maturidade e faixa de precisão; não usar precisão falsa. Projetos podem retroceder ou ser cancelados.

## 3. Registro inicial do portfólio
| ID | Projeto | Unidade | Estágio inicial registrado | CAPEX | Receita/backlog | Status |
|---|---|---|---|---|---|---|
| MEX-ENE-001 | UGEE1000BR — geração a etanol | Energia | conceito / G0; FEL-1 a executar e comprovar | Não validado | Sem contrato confirmado | UNVERIFIED |
| MEX-DIX-001 | DataIX Cloud — infraestrutura de data center | DataIX | conceito / G0; estudo de demanda e energia pendente | envelope de grupo não equivale a orçamento do projeto | Sem contrato confirmado | UNVERIFIED |
| MEX-SIL-001 | Coral NPU — fabless edge AI | Silicon | conceito / G0; IP, mercado e arquitetura a validar | Não validado | Sem contrato confirmado | UNVERIFIED |
| MEX-TUR-001 | TURBIX — plataforma/engenharia de turbinas | TURBIX | scaffold de especificação; execução física não comprovada | Não validado | Sem contrato confirmado | UNVERIFIED |
| MEX-TEC-001 | ParametrIX + VUC — plataforma de engenharia/verificação | Tecnologia | produto em desenvolvimento; milestones por evidência | envelope indicativo, não orçamento aprovado | Sem contratos confirmados neste registro | UNVERIFIED |
| MEX-AI-001 | MEX AI — agentes e automação | Tecnologia | produto/unidade proposta | Não validado | Sem contratos confirmados neste registro | UNVERIFIED |

O registro é um inventário inicial de conceitos/projetos citados no planejamento. Não declara que todos tenham sponsor, equipe, orçamento, estudo FEL concluído ou cliente.

## 4. CAPEX de referência de grupo (não alocado por projeto)
Envelope 2026–2030 de R$ 500–900 milhões em moeda constante de 2026: DataIX R$220–350m; Energia R$50–120m; Silicon R$70–160m; ParametrIX/VUC R$25–50m; MEX AI R$20–40m; TURBIX R$25–50m; capital de giro/contingência R$90–130m. Não somar novamente a budgets individuais até reconciliar perímetro, ano e natureza.

## 5. Backlog e receita — regras de controle
Cada registro deverá conter:
- opportunity_id / project_id / legal_entity;
- cliente e beneficiário final (restrito por acesso);
- contrato/PO/adjudicação, assinatura, validade e condições precedentes;
- valor total, saldo remanescente, moeda, impostos, reajustes e cronograma;
- escopo, entregáveis, aceite, garantias, multas e cancelamento;
- obrigação de desempenho e política de reconhecimento IFRS 15/CPC 47;
- receita reconhecida, faturada, recebida e backlog restante;
- probabilidade do pipeline e base objetiva para ponderação;
- fonte documental, hash, timestamp, autor e aprovador.
Não ponderar contrato assinado como pipeline. Não reconhecer receita por probabilidade comercial. Pipeline ponderado é métrica gerencial, não receita IFRS.

## 6. Stage-gate e liberação de capital
- G0/G1: apenas budget de estudo limitado e aprovado.
- G2: protótipo/testes e engenharia conceitual, com business case atualizado.
- G3: congelamento de escopo e modelo base, downside e stress; propostas de fornecedores; estratégia de licenças/contratos/funding.
- G4: FID somente após condições precedentes, funding, licenças críticas, demanda suficiente e aprovações.
- G5: pagamentos contra entregáveis verificados, change orders aprovados e forecast-at-completion atualizado.
Cancelamento ou suspensão quando critérios de retorno, segurança, integridade, compliance ou financiamento falharem.

## 7. KPIs do portfólio
CAPEX autorizado/comprometido/realizado; forecast-at-completion; contingência consumida; prazo e avanço físico; risco; contratos firmes; backlog executável; conversão de pipeline; margem contratada; caixa necessário; funding committed vs. uncommitted; incidentes e não conformidades. Reportar por projeto e consolidado, sem dupla contagem intragrupo.

## 8. Provas exigidas
Contrato assinado; PO/award; proposta e aceite; cotação vinculante; licença; estudo de engenharia; teste; laudo; medição; fatura; comprovante de pagamento; ata FID; contrato de dívida/equity. Documento sintético ou apresentação comercial não substitui evidência primária.

## 9. Responsabilidades
BU é dona do projeto e do forecast; PMO/MPPO governa processo e recursos; MEX Capital controla capital e modelo; Jurídico/Compliance valida contratos/licenças; HSE/engenharia responde por segurança e projeto; VUC verifica proveniência e integridade sem aprovar mérito de engenharia; comitê/órgão competente decide FID.
