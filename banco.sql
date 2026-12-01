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

	USE estacionamento;

	INSERT INTO cliente
	(nome, cpf, telefone, endereco, vaga_exclusiva, mensalidade)
	VALUES
	('João Pedro Silva', '11122233301', '(47) 99911-1111', 'Rua das Flores, 120', NULL, 0.00),
	('Maria Eduarda Santos', '22233344402', '(47) 99922-2222', 'Rua Brasil, 250', NULL, 0.00),
	('Carlos Henrique Oliveira', '33344455503', '(47) 99933-3333', 'Av. Central, 450', NULL, 0.00),
	('Ana Clara Souza', '44455566604', '(47) 99944-4444', 'Rua São Paulo, 80', NULL, 0.00),
	('Lucas Gabriel Costa', '55566677705', '(47) 99955-5555', 'Rua Blumenau, 310', NULL, 0.00),
	('Beatriz Martins Lima', '66677788806', '(47) 99966-6666', 'Rua XV de Novembro, 90', NULL, 0.00),
	('Rafael Mendes Ferreira', '77788899907', '(47) 99977-7777', 'Rua Joinville, 500', NULL, 0.00),
	('Juliana Ribeiro Alves', '88899911108', '(47) 99988-8888', 'Av. Getúlio Vargas, 150', NULL, 0.00),
	('Matheus Rodrigues Pereira', '99911122209', '(47) 99999-9999', 'Rua das Palmeiras, 60', NULL, 0.00),
	('Gabriela Fernandes Rocha', '12345678910', '(47) 99811-1010', 'Rua Paraná, 220', NULL, 0.00),
	('Felipe Augusto Carvalho', '23456789111', '(47) 99822-2020', 'Rua Santa Catarina, 340', NULL, 0.00),
	('Larissa Gomes Barbosa', '34567891212', '(47) 99833-3030', 'Rua Rio de Janeiro, 175', NULL, 0.00);

	INSERT INTO veiculo
	(placa, modelo, marca, cor, cliente_id)
	VALUES
	('ABC1D23', 'Civic', 'Honda', 'Preto', 1),
	('DEF4G56', 'Onix', 'Chevrolet', 'Branco', 2),
	('GHI7J89', 'Corolla', 'Toyota', 'Prata', 3),
	('KLM1N23', 'HB20', 'Hyundai', 'Vermelho', 4),
	('OPQ4R56', 'Compass', 'Jeep', 'Cinza', 5),
	('STU7V89', 'Argo', 'Fiat', 'Branco', 6),
	('WXY1Z23', 'Polo', 'Volkswagen', 'Preto', 7),
	('BRA2C34', 'Ka', 'Ford', 'Azul', 8),
	('JKL5M67', 'Creta', 'Hyundai', 'Prata', 9),
	('NOP8Q90', 'Tracker', 'Chevrolet', 'Cinza', 10),
	('RST1U23', 'T-Cross', 'Volkswagen', 'Branco', 11),
	('VWX4Y56', 'Kwid', 'Renault', 'Vermelho', 12);

	INSERT INTO movimento
	(veiculo_id, data_entrada, data_saida, vaga_utilizada, valor_pago)
	VALUES
	(1, NOW(), NULL, 'A17', 0.00),
	(2, NOW(), NULL, 'A03', 0.00),
	(3, NOW(), NULL, 'A29', 0.00),
	(4, NOW(), NULL, 'A08', 0.00),
	(5, NOW(), NULL, 'A35', 0.00),
	(6, NOW(), NULL, 'A12', 0.00),
	(7, NOW(), NULL, 'A24', 0.00),
	(8, NOW(), NULL, 'A05', 0.00),
	(9, NOW(), NULL, 'A31', 0.00),
	(10, NOW(), NULL, 'A14', 0.00),
	(11, NOW(), NULL, 'A39', 0.00),
	(12, NOW(), NULL, 'A21', 0.00);

	SELECT
		vg.codigo AS vaga,
		ve.placa,
		ve.modelo,
		c.nome AS cliente,
		CASE
			WHEN ve.placa IS NULL THEN 'LIVRE'
			ELSE 'OCUPADA'
		END AS status
	FROM vaga vg
	LEFT JOIN movimento m
		ON vg.codigo = m.vaga_utilizada
		AND m.data_saida IS NULL
	LEFT JOIN veiculo ve
		ON m.veiculo_id = ve.id
	LEFT JOIN cliente c
		ON ve.cliente_id = c.id
	ORDER BY vg.codigo;


	SELECT * FROM cliente;




