-- Missao 2 - consultas SQL (a gente roda uma por vez, juntos, as 21h)

-- 1) Ver os clientes
SELECT * FROM clientes;

-- 2) Juntar as duas tabelas: quem pegou quanto, e inadimpliu?
SELECT c.cliente_id, c.score, e.mes, e.limite, e.inadimplente
FROM clientes AS c
JOIN emprestimos AS e ON e.cliente_id = c.cliente_id;

-- 3) DESAFIO da noite: repetir em SQL o resultado da Missao 1
--    (taxa de inadimplencia por faixa de score: baixo < 600,
--     medio 600-699, alto 700+). A gente monta juntos, passo a passo.
