CREATE DATABASE IF NOT EXISTS estacionamento;
USE estacionamento;

CREATE TABLE IF NOT EXISTS usuario (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(80) NOT NULL,
    login VARCHAR(40) NOT NULL UNIQUE,
    senha VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS cliente (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    cpf VARCHAR(14) NOT NULL UNIQUE,
    telefone VARCHAR(20) NOT NULL,
    endereco VARCHAR(150),
    vaga_exclusiva VARCHAR(10) UNIQUE,
    mensalidade DECIMAL(10,2)
);

CREATE TABLE IF NOT EXISTS veiculo (
    id INT AUTO_INCREMENT PRIMARY KEY,
    placa VARCHAR(10) NOT NULL UNIQUE,
    modelo VARCHAR(60) NOT NULL,
    marca VARCHAR(50) NOT NULL,
    cor VARCHAR(30),
    cliente_id INT NOT NULL,
    FOREIGN KEY (cliente_id) REFERENCES cliente(id)
);

CREATE TABLE IF NOT EXISTS movimento (
    id INT AUTO_INCREMENT PRIMARY KEY,
    veiculo_id INT NOT NULL,
    data_entrada DATETIME NOT NULL,
    data_saida DATETIME NULL,
    vaga_utilizada VARCHAR(10),
    valor_pago DECIMAL(10,2) DEFAULT 0,
    FOREIGN KEY (veiculo_id) REFERENCES veiculo(id)
);

-- Usuário inicial para acessar o sistema:
INSERT INTO usuario (nome, login, senha)
SELECT 'Administrador', 'admin', '1234'
WHERE NOT EXISTS (SELECT 1 FROM usuario WHERE login='admin');
