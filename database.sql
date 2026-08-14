CREATE DATABASE IF NOT EXISTS ecommerce;

USE ecommerce;

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL
);

CREATE TABLE IF NOT EXISTS products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    description TEXT,
    price DECIMAL(10,2) NOT NULL,
    image VARCHAR(255)
);

INSERT INTO products (name, description, price, image)
VALUES
('Laptop', 'Powerful laptop for students and professionals', 49999.00, 'laptop.jpg'),
('Smartphone', 'Latest smartphone with great camera', 19999.00, 'phone.jpg'),
('Headphones', 'Wireless headphones with clear sound', 1999.00, 'headphones.jpg'),
('Keyboard', 'Mechanical keyboard for gaming and work', 2499.00, 'keyboard.jpg');

INSERT INTO users (name, email, password)
VALUES
('Sameer', 'sameer@example.com', '123456');