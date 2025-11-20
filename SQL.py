-- Estructura de Tablas (se asume MySQL)

-- Tabla 1: libros
CREATE TABLE IF NOT EXISTS libros (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(255) NOT NULL,
    autor VARCHAR(100) NOT NULL,
    estado ENUM('Disponible', 'Prestado') DEFAULT 'Disponible'
);

-- Tabla 2: usuarios
CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(150) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL
);

-- Datos de Prueba (se ejecutan en Clever Cloud) [cite: 93]
INSERT INTO libros (titulo, autor, estado) VALUES
('Cien años de soledad', 'G. García Márquez', 'Disponible'),
('1984', 'George Orwell', 'Prestado'),
('El Señor de los Anillos', 'J.R.R. Tolkien', 'Disponible');

INSERT INTO usuarios (nombre, email) VALUES
('Ana Pérez', 'ana@ejemplo.com'),
('Luis Gómez', 'luis@ejemplo.com');
