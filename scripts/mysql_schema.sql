
CREATE DATABASE IF NOT EXISTS acortador_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE acortador_db;

-- ── Tabla principal de enlaces
CREATE TABLE IF NOT EXISTS links (
    id           INT          AUTO_INCREMENT PRIMARY KEY,
    original_url TEXT         NOT NULL,
    short_code   VARCHAR(10)  NOT NULL UNIQUE,
    description  TEXT,
    created_at   DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_short_code (short_code)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ── Datos de prueba 
INSERT INTO links (original_url, short_code, description, created_at) VALUES
('https://www.google.com',   'abc123', 'Motor de búsqueda Google',        NOW()),
('https://www.github.com',   'xyz789', 'Plataforma de desarrollo GitHub', NOW()),
('https://www.python.org',   'py0001', 'Sitio oficial de Python',         NOW()),
('https://flask.palletsprojects.com', 'flsk01', 'Documentación oficial de Flask', NOW());

-- ── Verificar datos insertados ─
SELECT * FROM links;
