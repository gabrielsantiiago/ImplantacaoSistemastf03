SET NAMES utf8mb4;
SET CHARACTER SET utf8mb4;

CREATE TABLE IF NOT EXISTS posts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    author VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO posts (title, content, author) VALUES
('Bem-vindo ao Blog', 'Este é o primeiro post do nosso blog multi-container! Aqui você pode criar, editar e visualizar posts.', 'Admin'),
('Docker Compose', 'Docker Compose facilita a orquestração de múltiplos containers, permitindo definir toda a infraestrutura em um único arquivo YAML.', 'Gabriel'),
('Arquitetura de Microserviços', 'A arquitetura de microserviços permite escalar e manter aplicações de forma independente, melhorando a flexibilidade do sistema.', 'DevOps Team');
