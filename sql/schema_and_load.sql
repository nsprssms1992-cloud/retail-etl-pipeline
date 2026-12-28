CREATE DATABASE IF NOT EXISTS retail_db;
USE retail_db;

DROP TABLE IF EXISTS orders;
CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    order_date DATE,
    product VARCHAR(100),
    price DECIMAL(10, 2),
    qty INT,
    city VARCHAR(50),
    customer_email VARCHAR(100)
);

LOAD DATA LOCAL INFILE 'data/clean_orders.csv'
INTO TABLE orders
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;
