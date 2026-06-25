USE AgriculturaFamiliar;

INSERT INTO Produtor (nome, cpf, telefone, cidade)
VALUES
('João Silva', '11111111111', '81999990001', 'Afogados da Ingazeira'),
('Maria Souza', '22222222222', '81999990002', 'Tabira'),
('Pedro Santos', '33333333333', '81999990003', 'Carnaíba'),
('Ana Costa', '44444444444', '81999990004', 'Serra Talhada'),
('Lucas Oliveira', '55555555555', '81999990005', 'Arcoverde');


INSERT INTO Produto
(nome, categoria, preco, quantidade_estoque, id_produtor)
VALUES
('Tomate', 'Hortaliça', 5.00, 100, 1),
('Alface', 'Hortaliça', 3.00, 80, 1),
('Banana', 'Fruta', 4.50, 120, 2),
('Manga', 'Fruta', 6.00, 70, 3),
('Macaxeira', 'Raiz', 7.50, 50, 4);


INSERT INTO Feira
(nome, local_feira, data_feira)
VALUES
('Feira Central', 'Praça Principal', '2026-06-20'),
('Feira Rural', 'Centro Comunitário', '2026-06-21'),
('Feira da Agricultura Familiar', 'Mercado Público', '2026-06-22');