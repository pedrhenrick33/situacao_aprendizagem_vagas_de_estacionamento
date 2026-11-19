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

USE movimento;

CREATE TABLE IF NOT EXISTS vaga (
    codigo VARCHAR(10) PRIMARY KEY
);

INSERT IGNORE INTO vaga (codigo) VALUES
('A01'), ('A02'), ('A03'), ('A04'), ('A05'),
('A06'), ('A07'), ('A08'), ('A09'), ('A10'),
('A11'), ('A12'), ('A13'), ('A14'), ('A15'),
('A16'), ('A17'), ('A18'), ('A19'), ('A20'),
('A21'), ('A22'), ('A23'), ('A24'), ('A25'),
('A26'), ('A27'), ('A28'), ('A29'), ('A30'),
('A31'), ('A32'), ('A33'), ('A34'), ('A35'),
('A36'), ('A37'), ('A38'), ('A39'), ('A40');
 
SELECT * FROM vaga;
