CREATE DATABASE IF NOT EXISTS examen_api CHARACTER SET utf8mb4;
USE examen_api;

CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(100) NOT NULL
);

-- Contraseñas de prueba: admin / admin123  y  lugox / lugox123
INSERT INTO usuarios (username, password_hash) VALUES
('admin', '$2b$12$mWIpkjgh78LlW6dHf30gD.owLAhKzMl3Th8K7sW4tUcDGlUfKt19G'),
('lugox', '$2b$12$sXF59buu3sNeZ59iYei1juTssMkNWHxbsuSiGW4KJq3ZgopUwl4Xq');
