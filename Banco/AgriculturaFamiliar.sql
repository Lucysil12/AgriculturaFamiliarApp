CREATE DATABASE AgriculturaFamiliar;
USE AgriculturaFamiliar;

CREATE TABLE Produtor (
    id_produtor INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(50) NOT NULL,
    cpf VARCHAR(14) UNIQUE NOT NULL,
    telefone VARCHAR(20),
    cidade VARCHAR(60)
);

CREATE TABLE Produto (
    id_produto INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(50) NOT NULL,
    categoria VARCHAR(50),
    preco DECIMAL(10,2) NOT NULL,
    quantidade_estoque INT NOT NULL,
    id_produtor INT NOT NULL,

    FOREIGN KEY (id_produtor) REFERENCES Produtor(id_produtor),

    UNIQUE (nome, id_produtor)
);

CREATE TABLE Feira (
    id_feira INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(50) NOT NULL,
    local_feira VARCHAR(50) NOT NULL,
    data_feira DATE NOT NULL,

    UNIQUE (nome, data_feira)
);

CREATE TABLE Venda (
    id_venda INT AUTO_INCREMENT PRIMARY KEY,
    data_venda DATETIME NOT NULL,
    forma_pagamento ENUM('Pix','Dinheiro','Cartão') NOT NULL,
    valor_total DECIMAL(10,2) DEFAULT 0.00,
    id_feira INT NOT NULL,

    FOREIGN KEY (id_feira) REFERENCES Feira(id_feira)
);

CREATE TABLE Item_Venda (
    id_item INT AUTO_INCREMENT PRIMARY KEY,
    id_venda INT NOT NULL,
    id_produto INT NOT NULL,
    quantidade INT NOT NULL,
    valor_unitario DECIMAL(10,2) NOT NULL,
    subtotal DECIMAL(10,2) NOT NULL,

    FOREIGN KEY (id_venda) REFERENCES Venda(id_venda),
    FOREIGN KEY (id_produto) REFERENCES Produto(id_produto)
);