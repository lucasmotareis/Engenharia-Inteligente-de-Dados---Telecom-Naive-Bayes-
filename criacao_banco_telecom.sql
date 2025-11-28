CREATE TABLE cliente (
    id_cliente SERIAL PRIMARY KEY,
    customerid VARCHAR(20) UNIQUE,
    gender VARCHAR(10),
    seniorcitizen INT,
    partner VARCHAR(5),
    dependents VARCHAR(5)
);

CREATE TABLE contrato (
    id_contrato SERIAL PRIMARY KEY,
    id_cliente INT REFERENCES cliente(id_cliente),
    tenure INT,
    contract VARCHAR(20),
    paperlessbilling VARCHAR(5),
    paymentmethod VARCHAR(40)
);

CREATE TABLE servicos_internet (
    id_internet SERIAL PRIMARY KEY,
    id_contrato INT REFERENCES contrato(id_contrato),
    internetservice VARCHAR(20),
    onlinesecurity VARCHAR(30),
    onlinebackup VARCHAR(30),
    deviceprotection VARCHAR(30),
    techsupport VARCHAR(30),
    streamingtv VARCHAR(30),
    streamingmovies VARCHAR(30)
);

CREATE TABLE servicos_telefonia (
    id_telefonia SERIAL PRIMARY KEY,
    id_contrato INT REFERENCES contrato(id_contrato),
    phoneservice VARCHAR(5),
    multiplelines VARCHAR(30)
);

CREATE TABLE faturamento (
    id_faturamento SERIAL PRIMARY KEY,
    id_contrato INT REFERENCES contrato(id_contrato),
    monthlycharges NUMERIC(10,2),
    totalcharges NUMERIC(10,2)
);

CREATE TABLE status_contrato (
    id_status SERIAL PRIMARY KEY,
    id_contrato INT REFERENCES contrato(id_contrato),
    status VARCHAR(10)  -- 'Ativo' ou 'Cancelado'
);



SELECT * FROM cliente;
SELECT * FROM contrato;
SELECT * FROM servicos_internet;
SELECT * FROM servicos_telefonia;
SELECT * FROM faturamento ;
SELECT * FROM status_contrato;




