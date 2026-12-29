# Missão 2 — Banco de dados + SQL: a mesma carteira, como empresa faz

**Pergunta (a mesma da Missão 1, de propósito):** score menor inadimple mais?
Na Missão 1 você respondeu com pandas. Agora vai responder com SQL — que é
como os dados vivem de verdade dentro de uma empresa. Se os dois caminhos
chegarem no mesmo número (baixo 67%, médio 20%, alto 0%), você provou que
entendeu os dois.

## O que muda na modelagem
Em vez de uma tabela só (o CSV), os dados ficam em duas tabelas ligadas:
- `clientes` — quem a pessoa é: `cliente_id`, `renda_mensal`, `score`
- `emprestimos` — o que ela pegou: `emprestimo_id`, `cliente_id`, `mes`, `limite`, `inadimplente`

A ligação é o `cliente_id`. Juntar as duas de volta é o famoso `JOIN`.

## Hoje à noite (etapa 1, uns 20–30 min depois do inglês)
1. Criar a pasta `missao2` do lado da `missao1` e descompactar este kit nela.
2. Abrir a pasta no VS Code (Arquivo > Abrir Pasta, ou `Ctrl + K` depois `Ctrl + O`).
3. Rodar `criar_banco.py` no terminal (Terminal > Novo Terminal, ou `` Ctrl + ' ``):
   `python criar_banco.py` — sem instalar nada, o SQLite já vem no Python.
4. Rodar as consultas 1 e 2 de `consultas.sql` comigo, uma por vez.
5. Montar juntos a consulta 3: o `groupby` da Missão 1 virando `GROUP BY` em SQL.

## Depois (próximas noites, sem pressa)
- Tabela `pagamentos`, clientes em atraso, CTE e função de janela (ranking de risco).
- Scripts `.sql` + README no GitHub, como na Missão 1.

## Termos em inglês da missão
database (banco de dados) · table (tabela) · query (consulta) ·
join (juntar tabelas) · default rate (taxa de inadimplência)
