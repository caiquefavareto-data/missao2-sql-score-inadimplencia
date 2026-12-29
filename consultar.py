"""Missao 2 - rodar consultas SQL no banco carteira.db.

Uso: edite a consulta na variavel CONSULTA e rode: python consultar.py
"""
import sqlite3

CONSULTA = "SELECT CASE WHEN c.score < 600 THEN 'baixo' WHEN c.score < 700 THEN 'medio' ELSE 'alto' END AS faixa, AVG(e.inadimplente) AS taxa FROM clientes AS c JOIN emprestimos AS e ON e.cliente_id = c.cliente_id GROUP BY faixa"

conexao = sqlite3.connect("carteira.db")
for linha in conexao.execute(CONSULTA):
    print(linha)
conexao.close()
