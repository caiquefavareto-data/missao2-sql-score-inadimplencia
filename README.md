# Missão 2 — Score de crédito e inadimplência em SQL

**Pergunta:** clientes com score de crédito menor inadimpliram mais nesta carteira?

Na Missão 1, respondi com Python e pandas. Aqui, a mesma carteira fictícia de 12 clientes vive em um banco de dados SQLite, em duas tabelas ligadas por `cliente_id`:

- `clientes` — `cliente_id`, `renda_mensal`, `score`
- `emprestimos` — `emprestimo_id`, `cliente_id`, `mes`, `limite`, `inadimplente`

## O que fiz
- Criei o banco `carteira.db` com `criar_banco.py` (só biblioteca padrão do Python).
- Consultei os clientes com `SELECT * FROM clientes`.
- Juntei as duas tabelas com `JOIN` pelo `cliente_id`.
- Reproduzi o resultado da Missão 1 com `CASE WHEN` (faixa de score), `AVG` (taxa) e `GROUP BY` (agrupamento).

## Resultado
| Faixa de score | Taxa de inadimplência |
|---|---|
| Baixo (< 600) | 67% |
| Médio (600–699) | 20% |
| Alto (700+) | 0% |

O resultado em SQL bateu exatamente com o resultado em pandas da Missão 1.

## Interpretação
1. Os números mostram que, quanto maior o score do cliente, menor a chance de ficar inadimplente.
2. É um grupo pequeno (12 clientes fictícios), então não dá para se basear só nesta tabela — é apenas uma amostra.
3. Antes de negar crédito só pelo score, eu pediria o histórico de crédito completo e dados que o score não captura, como renda atual e comprometimento da renda.

## English summary
Using SQL on a SQLite database, I reproduced my Mission 1 pandas analysis: low credit score clients (< 600) defaulted at a 67% rate, versus 20% for medium scores and 0% for high scores (700+). The project practices table modeling, JOIN, CASE WHEN, AVG and GROUP BY on a fictitious 12-client credit portfolio.
