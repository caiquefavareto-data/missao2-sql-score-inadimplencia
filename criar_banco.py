"""Missao 2 - etapa 1: criar o banco SQLite da carteira de credito.
Usa so a biblioteca padrao do Python (sqlite3): nada para instalar.
"""
import sqlite3

clientes = [
    # cliente_id, renda_mensal, score
    (1, 2800, 620), (2, 4200, 710), (3, 1900, 540), (4, 3500, 680),
    (5, 2200, 580), (6, 6100, 760), (7, 3100, 640), (8, 1700, 510),
    (9, 4800, 730), (10, 2600, 600), (11, 3900, 690), (12, 5400, 740),
]
emprestimos = [
    # emprestimo_id, cliente_id, mes, limite, inadimplente (1 = sim, 0 = nao)
    (1, 1, "2026-01", 4500, 0), (2, 2, "2026-01", 8000, 0),
    (3, 3, "2026-01", 3000, 1), (4, 4, "2026-02", 6000, 0),
    (5, 5, "2026-02", 3500, 0), (6, 6, "2026-02", 12000, 0),
    (7, 7, "2026-03", 5000, 0), (8, 8, "2026-03", 2500, 1),
    (9, 9, "2026-03", 9000, 0), (10, 10, "2026-04", 4000, 1),
    (11, 11, "2026-04", 7000, 0), (12, 12, "2026-04", 10000, 0),
]

conexao = sqlite3.connect("carteira.db")
cursor = conexao.cursor()
cursor.executescript("""
DROP TABLE IF EXISTS emprestimos;
DROP TABLE IF EXISTS clientes;
CREATE TABLE clientes (
    cliente_id   INTEGER PRIMARY KEY,
    renda_mensal REAL NOT NULL,
    score        INTEGER NOT NULL
);
CREATE TABLE emprestimos (
    emprestimo_id INTEGER PRIMARY KEY,
    cliente_id    INTEGER NOT NULL REFERENCES clientes(cliente_id),
    mes           TEXT NOT NULL,
    limite        REAL NOT NULL,
    inadimplente  INTEGER NOT NULL
);
""")
cursor.executemany("INSERT INTO clientes VALUES (?, ?, ?)", clientes)
cursor.executemany("INSERT INTO emprestimos VALUES (?, ?, ?, ?, ?)", emprestimos)
conexao.commit()

for tabela in ("clientes", "emprestimos"):
    total = cursor.execute(f"SELECT COUNT(*) FROM {tabela}").fetchone()[0]
    print(f"{tabela}: {total} linhas")
conexao.close()
print("Banco carteira.db criado. Missao 2 pronta para comecar.")
