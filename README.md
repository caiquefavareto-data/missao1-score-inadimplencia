# Missão 1 — Score de crédito e inadimplência (Python + pandas)

**Pergunta:** clientes com score de crédito menor inadimpliram mais nesta carteira?

## O que fiz
- Carreguei uma carteira de crédito fictícia de 12 clientes com `pandas`.
- Criei a coluna `faixa_score`: baixo (< 600), médio (600–699) e alto (700+).
- Agrupei os clientes por faixa e calculei a taxa de inadimplência de cada uma.
- Gerei um gráfico de barras com o resultado.

## Resultado
| Faixa de score | Taxa de inadimplência |
|---|---|
| Baixo (< 600) | 67% |
| Médio (600–699) | 20% |
| Alto (700+) | 0% |

## Interpretação
1. Os números mostram que, quanto maior o score do cliente, menor a chance de ficar inadimplente.
2. É um grupo pequeno (12 clientes fictícios), então não dá para se basear só nesta tabela — é apenas uma amostra.
3. Antes de negar crédito só pelo score, eu pediria o histórico de crédito completo e dados que o score não captura, como renda atual e comprometimento da renda.

## English summary
Using Python and pandas, I analyzed a fictitious credit portfolio of 12 clients. Clients with a low credit score (< 600) defaulted at a 67% rate, versus 20% for medium scores and 0% for high scores (700+). The sample is too small to prove anything, but it shows how credit risk analysis works in practice.
