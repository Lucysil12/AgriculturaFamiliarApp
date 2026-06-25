USE AgriculturaFamiliar;

CREATE VIEW vw_produtos_produtores AS
SELECT p.nome AS produto, p.categoria, p.preco, p.quantidade_estoque, pr.nome AS produtor, pr.cpf, pr.cidade
FROM Produto p
JOIN Produtor pr ON p.id_produtor = pr.id_produtor;


CREATE VIEW vw_vendas_feiras AS
SELECT v.data_venda, v.forma_pagamento, v.valor_total, f.nome AS feira, f.local_feira, f.data_feira
FROM Venda v
JOIN Feira f ON v.id_feira = f.id_feira;


CREATE VIEW vw_itens_venda AS
SELECT p.nome AS produto, pr.nome AS produtor, pr.cpf, iv.quantidade, iv.valor_unitario, iv.subtotal, v.data_venda
FROM Item_Venda iv
JOIN Venda v ON iv.id_venda = v.id_venda
JOIN Produto p ON iv.id_produto = p.id_produto
JOIN Produtor pr ON p.id_produtor = pr.id_produtor;


CREATE VIEW vw_faturamento AS
SELECT DATE(data_venda) AS data_venda, COUNT(*) AS total_vendas, SUM(valor_total) AS total_faturado
FROM Venda
GROUP BY DATE(data_venda);


DELIMITER $$
CREATE FUNCTION fn_calcular_subtotal(p_quantidade INT, p_valor DECIMAL(10,2))
RETURNS DECIMAL(10,2)
DETERMINISTIC
BEGIN
  RETURN p_quantidade * p_valor;
END $$
DELIMITER ;


DELIMITER $$
CREATE PROCEDURE sp_cadastrar_produtor(p_nome VARCHAR(50), p_cpf VARCHAR(14), p_telefone VARCHAR(20), p_cidade VARCHAR(60))
BEGIN
  INSERT INTO Produtor (nome, cpf, telefone, cidade)
  VALUES (p_nome, p_cpf, p_telefone, p_cidade);
END $$
DELIMITER ;


DELIMITER $$
CREATE PROCEDURE sp_cadastrar_produto(p_nome VARCHAR(50), p_categoria VARCHAR(50), p_preco DECIMAL(10,2), 
p_quantidade_estoque INT, p_cpf_produtor VARCHAR(14))
BEGIN
  DECLARE v_id_produtor INT;

  SELECT id_produtor INTO v_id_produtor
  FROM Produtor
  WHERE cpf = p_cpf_produtor;

  IF v_id_produtor IS NULL THEN
    SIGNAL SQLSTATE '45000'
    SET MESSAGE_TEXT = 'Produtor não encontrado';
  ELSE
    INSERT INTO Produto (nome, categoria, preco, quantidade_estoque, id_produtor)
    VALUES (p_nome, p_categoria, p_preco, p_quantidade_estoque, v_id_produtor);
  END IF;
END $$
DELIMITER ;


DELIMITER $$
CREATE PROCEDURE sp_cadastrar_feira(p_nome VARCHAR(50), p_local_feira VARCHAR(50), p_data_feira DATE)
BEGIN
  INSERT INTO Feira (nome, local_feira, data_feira)
  VALUES (p_nome, p_local_feira, p_data_feira);
END $$
DELIMITER ;


DELIMITER $$
CREATE PROCEDURE sp_registrar_venda(p_nome_feira VARCHAR(50), p_data_feira DATE, p_forma_pagamento VARCHAR(20))
BEGIN
  DECLARE v_id_feira INT;

  SELECT id_feira INTO v_id_feira
  FROM Feira
  WHERE nome = p_nome_feira AND data_feira = p_data_feira;

  IF v_id_feira IS NULL THEN
    SIGNAL SQLSTATE '45000'
    SET MESSAGE_TEXT = 'Feira não encontrada';
  ELSE
    INSERT INTO Venda (data_venda, forma_pagamento, valor_total, id_feira)
    VALUES (NOW(), p_forma_pagamento, 0.00, v_id_feira);
  END IF;
END $$
DELIMITER ;


DELIMITER $$
CREATE PROCEDURE sp_adicionar_item_venda(p_nome_feira VARCHAR(50), p_data_feira DATE, p_nome_produto VARCHAR(50),
p_cpf_produtor VARCHAR(14), p_quantidade INT)
BEGIN
  DECLARE v_id_venda INT;
  DECLARE v_id_produto INT;

  SELECT v.id_venda INTO v_id_venda
  FROM Venda v
  JOIN Feira f ON v.id_feira = f.id_feira
  WHERE f.nome = p_nome_feira AND f.data_feira = p_data_feira
  ORDER BY v.id_venda DESC LIMIT 1;

  SELECT p.id_produto INTO v_id_produto
  FROM Produto p
  JOIN Produtor pr ON p.id_produtor = pr.id_produtor
  WHERE p.nome = p_nome_produto AND pr.cpf = p_cpf_produtor
  LIMIT 1;

  IF v_id_venda IS NULL THEN
    SIGNAL SQLSTATE '45000'
    SET MESSAGE_TEXT = 'Venda não encontrada';
  ELSEIF v_id_produto IS NULL THEN
    SIGNAL SQLSTATE '45000'
    SET MESSAGE_TEXT = 'Produto não encontrado';
  ELSE
    INSERT INTO Item_Venda (id_venda, id_produto, quantidade, valor_unitario, subtotal)
    VALUES (v_id_venda, v_id_produto, p_quantidade, 0.00, 0.00);
  END IF;
END $$
DELIMITER ;


DELIMITER $$
CREATE TRIGGER trg_verificar_estoque
BEFORE INSERT ON Item_Venda
FOR EACH ROW
BEGIN
  DECLARE v_estoque INT;
  DECLARE v_preco DECIMAL(10,2);

  SELECT quantidade_estoque, preco INTO v_estoque, v_preco
  FROM Produto
  WHERE id_produto = NEW.id_produto;

  IF NEW.quantidade <= 0 THEN
    SIGNAL SQLSTATE '45000'
    SET MESSAGE_TEXT = 'Quantidade inválida';
  END IF;

  IF NEW.quantidade > v_estoque THEN
    SIGNAL SQLSTATE '45000'
    SET MESSAGE_TEXT = 'Estoque insuficiente';
  END IF;

  SET NEW.valor_unitario = v_preco;
  SET NEW.subtotal = fn_calcular_subtotal(NEW.quantidade, v_preco);
END $$
DELIMITER ;


DELIMITER $$
CREATE TRIGGER trg_baixar_estoque
AFTER INSERT ON Item_Venda
FOR EACH ROW
BEGIN
  UPDATE Produto
  SET quantidade_estoque = quantidade_estoque - NEW.quantidade
  WHERE id_produto = NEW.id_produto;

  UPDATE Venda
  SET valor_total = valor_total + NEW.subtotal
  WHERE id_venda = NEW.id_venda;
END $$
DELIMITER ;