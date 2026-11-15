-- =====================================================
-- SISTEMA DE GESTIÓN DE BIBLIOTECA
-- Base de datos para MySQL Workbench
-- =====================================================

DROP DATABASE IF EXISTS biblioteca_biblicas;

CREATE DATABASE biblioteca_biblicas
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE biblioteca_biblicas;


-- =====================================================
-- 1. TABLA USUARIOS
-- =====================================================

CREATE TABLE usuarios (
    id_usuario INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    telefono VARCHAR(20),
    email VARCHAR(100) UNIQUE
);


-- =====================================================
-- 2. TABLA LIBROS
-- =====================================================

CREATE TABLE libros (
    id_libro INT AUTO_INCREMENT PRIMARY KEY,
    isbn VARCHAR(20) NOT NULL UNIQUE,
    titulo VARCHAR(150) NOT NULL,
    autor VARCHAR(100) NOT NULL,
    anio_publicacion INT NOT NULL,
    editorial VARCHAR(100) NOT NULL,
    
    -- Datos especiales para nuestra biblioteca de Biblias
    version_biblica VARCHAR(50),
    tipo_modelo VARCHAR(100),
    idioma VARCHAR(50) NOT NULL DEFAULT 'Español',
    
    copias_totales INT NOT NULL DEFAULT 1,
    copias_disponibles INT NOT NULL DEFAULT 1,

    CONSTRAINT chk_anio
        CHECK (anio_publicacion BETWEEN 1000 AND 2100),

    CONSTRAINT chk_copias_totales
        CHECK (copias_totales >= 0),

    CONSTRAINT chk_copias_disponibles
        CHECK (copias_disponibles >= 0),

    CONSTRAINT chk_disponibles_totales
        CHECK (copias_disponibles <= copias_totales)
);


-- =====================================================
-- 3. TABLA PRESTAMOS
-- =====================================================

CREATE TABLE prestamos (
    id_prestamo INT AUTO_INCREMENT PRIMARY KEY,
    id_libro INT NOT NULL,
    id_usuario INT NOT NULL,
    fecha_prestamo DATE NOT NULL,
    fecha_devolucion DATE NOT NULL,
    fecha_devolucion_real DATE NULL,
    
    estado ENUM(
        'Prestado',
        'Devuelto'
    ) NOT NULL DEFAULT 'Prestado',

    FOREIGN KEY (id_libro)
        REFERENCES libros(id_libro),

    FOREIGN KEY (id_usuario)
        REFERENCES usuarios(id_usuario),

    CONSTRAINT chk_fechas_prestamo
        CHECK (fecha_devolucion >= fecha_prestamo)
);


-- =====================================================
-- 4. REGISTRAR USUARIOS DE PRUEBA
-- =====================================================

INSERT INTO usuarios (nombre, telefono, email)
VALUES
('José Rondón', '809-555-0101', 'jose@biblioteca.com'),
('María Pérez', '809-555-0102', 'maria@biblioteca.com'),
('Juan Martínez', '809-555-0103', 'juan@biblioteca.com'),
('Ana Rodríguez', '809-555-0104', 'ana@biblioteca.com'),
('Pedro Sánchez', '809-555-0105', 'pedro@biblioteca.com');


-- =====================================================
-- 5. REGISTRAR LAS 20 BIBLIAS
-- =====================================================

INSERT INTO libros
(isbn, titulo, autor, anio_publicacion, editorial,
 version_biblica, tipo_modelo, idioma,
 copias_totales, copias_disponibles)
VALUES

('BIB-001', 'Santa Biblia Reina-Valera', 'Varios',
 1960, 'Sociedades Bíblicas',
 'RVR1960', 'Estándar', 'Español', 5, 5),

('BIB-002', 'Biblia de Estudio', 'Varios',
 2015, 'Editorial Vida',
 'RVR1960', 'Estudio', 'Español', 4, 4),

('BIB-003', 'Biblia Bilingüe', 'Varios',
 2018, 'Editorial Vida',
 'RVR1960 / KJV', 'Bilingüe', 'Español / Inglés', 3, 3),

('BIB-004', 'Biblia para Jóvenes', 'Varios',
 2020, 'Editorial Vida',
 'NVI', 'Juvenil', 'Español', 4, 4),

('BIB-005', 'Biblia de Apuntes', 'Varios',
 2021, 'Tyndale',
 'NTV', 'Apuntes', 'Español', 3, 3),

('BIB-006', 'Biblia Ilustrada', 'Varios',
 2019, 'Editorial Vida',
 'NVI', 'Ilustrada', 'Español', 3, 3),

('BIB-007', 'Biblia Letra Gigante', 'Varios',
 2020, 'Sociedades Bíblicas',
 'RVR1960', 'Letra gigante', 'Español', 5, 5),

('BIB-008', 'Biblia Devocional', 'Varios',
 2021, 'Tyndale',
 'NTV', 'Devocional', 'Español', 3, 3),

('BIB-009', 'Biblia Cronológica', 'Varios',
 2023, 'Editorial Vida',
 'NBLA', 'Cronológica / Estudio', 'Español', 2, 2),

('BIB-010', 'Holy Bible', 'Various',
 2020, 'Thomas Nelson',
 'KJV', 'Estándar', 'Inglés', 3, 3),

('BIB-011', 'Biblia para Niños', 'Varios',
 2021, 'Sociedades Bíblicas',
 'TLA', 'Infantil / Ilustrada', 'Español', 5, 5),

('BIB-012', 'Biblia Temática', 'Varios',
 2019, 'Editorial Vida',
 'RVR1960', 'Temática', 'Español', 2, 2),

('BIB-013', 'Biblia de Referencias', 'Varios',
 2018, 'Editorial Caribe',
 'RVR1960', 'Referencias', 'Español', 3, 3),

('BIB-014', 'Biblia Compacta', 'Varios',
 2020, 'Editorial Vida',
 'NVI', 'Compacta', 'Español', 4, 4),

('BIB-015', 'Biblia de Estudio Bilingüe', 'Varios',
 2022, 'Editorial Vida',
 'NVI / NIV', 'Estudio / Bilingüe', 'Español / Inglés', 2, 2),

('BIB-016', 'Biblia para Mujeres', 'Varios',
 2021, 'Tyndale',
 'NTV', 'Devocional / Mujeres', 'Español', 3, 3),

('BIB-017', 'Biblia para Hombres', 'Varios',
 2020, 'Editorial Vida',
 'NVI', 'Devocional / Hombres', 'Español', 3, 3),

('BIB-018', 'Biblia Familiar', 'Varios',
 2017, 'Sociedades Bíblicas',
 'RVR1960', 'Familiar', 'Español', 2, 2),

('BIB-019', 'Biblia para Journaling', 'Varios',
 2022, 'Tyndale',
 'NTV', 'Journaling / Apuntes', 'Español', 3, 3),

('BIB-020', 'Biblia de Estudio Apologética', 'Varios',
 2021, 'Editorial Vida',
 'RVR1960', 'Estudio / Apologética', 'Español', 2, 2);


-- =====================================================
-- 6. READ
-- CONSULTAR TODOS LOS LIBROS
-- =====================================================

SELECT * FROM libros;


-- =====================================================
-- 7. MOSTRAR INFORMACIÓN PRINCIPAL
-- =====================================================

SELECT
    id_libro,
    isbn,
    titulo,
    version_biblica,
    tipo_modelo,
    idioma,
    copias_disponibles
FROM libros;


-- =====================================================
-- 8. BUSCAR LIBRO POR TÍTULO
-- =====================================================

SELECT *
FROM libros
WHERE titulo LIKE '%Estudio%';


-- =====================================================
-- 9. BUSCAR LIBRO POR AUTOR
-- =====================================================

SELECT *
FROM libros
WHERE autor LIKE '%Varios%';


-- =====================================================
-- 10. BUSCAR POR VERSIÓN BÍBLICA
-- Ejemplo: RVR1960
-- =====================================================

SELECT *
FROM libros
WHERE version_biblica LIKE '%RVR1960%';


-- =====================================================
-- 11. BUSCAR BIBLIAS BILINGÜES
-- =====================================================

SELECT *
FROM libros
WHERE tipo_modelo LIKE '%Bilingüe%';


-- =====================================================
-- 12. BUSCAR POR IDIOMA
-- =====================================================

SELECT *
FROM libros
WHERE idioma LIKE '%Inglés%';


-- =====================================================
-- 13. UPDATE
-- MODIFICAR INFORMACIÓN DE UN LIBRO
-- =====================================================

UPDATE libros
SET
    editorial = 'Editorial Actualizada',
    copias_totales = 6,
    copias_disponibles = 6
WHERE id_libro = 1;


-- =====================================================
-- 14. DELETE
-- ELIMINAR UN LIBRO
-- IMPORTANTE: la confirmación SI/NO se gestionará
-- posteriormente desde Python.
-- =====================================================

-- Ejemplo:
-- DELETE FROM libros
-- WHERE id_libro = 20;


-- =====================================================
-- 15. REGISTRAR UN PRÉSTAMO
-- =====================================================

INSERT INTO prestamos
(id_libro, id_usuario, fecha_prestamo, fecha_devolucion, estado)
VALUES
(1, 1, CURDATE(), DATE_ADD(CURDATE(), INTERVAL 7 DAY), 'Prestado');


-- Reducimos una copia disponible
UPDATE libros
SET copias_disponibles = copias_disponibles - 1
WHERE id_libro = 1
AND copias_disponibles > 0;


-- =====================================================
-- 16. CONSULTAR TODOS LOS PRÉSTAMOS
-- =====================================================

SELECT * FROM prestamos;


-- =====================================================
-- 17. CONSULTAR PRÉSTAMOS CON NOMBRE DEL USUARIO
-- Y LIBRO
-- =====================================================

SELECT
    p.id_prestamo,
    u.nombre AS usuario,
    l.titulo AS libro,
    l.version_biblica,
    p.fecha_prestamo,
    p.fecha_devolucion,
    p.estado
FROM prestamos p

INNER JOIN usuarios u
ON p.id_usuario = u.id_usuario

INNER JOIN libros l
ON p.id_libro = l.id_libro;


-- =====================================================
-- 18. REGISTRAR DEVOLUCIÓN
-- =====================================================

UPDATE prestamos
SET
    estado = 'Devuelto',
    fecha_devolucion_real = CURDATE()
WHERE id_prestamo = 1;


-- Devolvemos la copia al inventario
UPDATE libros
SET copias_disponibles = copias_disponibles + 1
WHERE id_libro = 1;


-- =====================================================
-- 19. LIBROS DISPONIBLES
-- =====================================================

SELECT
    id_libro,
    titulo,
    version_biblica,
    tipo_modelo,
    copias_disponibles
FROM libros
WHERE copias_disponibles > 0;


-- =====================================================
-- 20. PRÉSTAMOS ACTIVOS
-- =====================================================

SELECT
    p.id_prestamo,
    u.nombre,
    l.titulo,
    p.fecha_prestamo,
    p.fecha_devolucion
FROM prestamos p

INNER JOIN usuarios u
ON p.id_usuario = u.id_usuario

INNER JOIN libros l
ON p.id_libro = l.id_libro

WHERE p.estado = 'Prestado';


-- =====================================================
-- 21. BUSCADOR GENERAL TÍTULO/AUTOR
-- =====================================================

SELECT *
FROM libros
WHERE titulo LIKE '%Biblia%'
OR autor LIKE '%Biblia%';


-- =====================================================
-- 22. CONTAR CANTIDAD DE LIBROS REGISTRADOS
-- =====================================================

SELECT COUNT(*) AS libros_registrados
FROM libros;


-- =====================================================
-- 23. MOSTRAR USUARIOS
-- =====================================================

SELECT * FROM usuarios;