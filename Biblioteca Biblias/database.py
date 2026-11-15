"""
Modulo de conexion e inicializacion de MySQL para la biblioteca.

Instalacion:
    pip install mysql-connector-python

Ajusta MYSQL_PASSWORD con la contrasena de tu servidor MySQL.
La base de datos debe existir previamente en MySQL Workbench.
"""

import mysql.connector
from mysql.connector import Error

MYSQL_HOST = "localhost"
MYSQL_USER = "root"
MYSQL_PASSWORD = "JotaBase12"
MYSQL_DATABASE = "biblioteca_biblicas"


def conectar():
    """Devuelve una conexion activa o None si ocurre un error."""
    try:
        conexion = mysql.connector.connect(
            host=MYSQL_HOST,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD,
            database=MYSQL_DATABASE
        )
        if conexion.is_connected():
            return conexion
    except Error as error:
        print(f"Error al conectar con MySQL: {error}")
    return None


def inicializar_db():
    """
    Comprueba que la base de datos este disponible.
    Devuelve True si la conexion funciona y False si falla.
    """
    conexion = conectar()
    if conexion is None:
        return False

    try:
        print(f"Base de datos '{MYSQL_DATABASE}' conectada correctamente.")
        return True
    finally:
        conexion.close()


def obtener_libros():
    """Obtiene todos los libros mapeados como diccionarios para el Main."""
    conexion = conectar()
    if conexion is None:
        return []
    
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT id_libro, isbn, titulo, autor, anio_publicacion AS anio, editorial, copias_disponibles FROM libros")
        resultados = cursor.fetchall()
        return resultados
    except Error as error:
        print(f"Error al consultar los libros: {error}")
        return []
    finally:
        cursor.close()
        conexion.close()


def buscar_libros(termino):
    """Busca libros por título o autor devolviendo diccionarios."""
    conexion = conectar()
    if conexion is None:
        return []
    
    try:
        cursor = conexion.cursor(dictionary=True)
        query = """
            SELECT id_libro, isbn, titulo, autor, anio_publicacion AS anio, editorial, copias_disponibles 
            FROM libros 
            WHERE titulo LIKE %s OR autor LIKE %s
        """
        valor = f"%{termino}%"
        cursor.execute(query, (valor, valor))
        resultados = cursor.fetchall()
        return resultados
    except Error as error:
        print(f"Error al buscar libros: {error}")
        return []
    finally:
        cursor.close()
        conexion.close()


def buscar_libro_id(id_libro):
    """Busca un libro específico por su ID."""
    conexion = conectar()
    if conexion is None:
        return None
    
    try:
        cursor = conexion.cursor(dictionary=True)
        query = """
            SELECT id_libro, isbn, titulo, autor, anio_publicacion AS anio, editorial, copias_disponibles 
            FROM libros 
            WHERE id_libro = %s
        """
        cursor.execute(query, (id_libro,))
        resultado = cursor.fetchone()
        return resultado
    except Error as error:
        print(f"Error al buscar libro por ID: {error}")
        return None
    finally:
        cursor.close()
        conexion.close()


def registrar_libro(libro):
    """Inserta un nuevo libro en la base de datos."""
    conexion = conectar()
    if conexion is None:
        return
    
    try:
        cursor = conexion.cursor()
        query = """
            INSERT INTO libros (isbn, titulo, autor, anio_publicacion, editorial, copias_totales, copias_disponibles)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        valores = (
            libro.isbn,
            libro.titulo,
            libro.autor,
            libro.anio,
            libro.editorial,
            libro.copias_disponibles,
            libro.copias_disponibles
        )
        cursor.execute(query, valores)
        conexion.commit()
    except Error as error:
        print(f"Error al registrar el libro en MySQL: {error}")
    finally:
        cursor.close()
        conexion.close()


def modificar_libro(id_libro, isbn, titulo, autor, anio, editorial, copias):
    """Modifica los datos de un libro existente."""
    conexion = conectar()
    if conexion is None:
        return
    
    try:
        cursor = conexion.cursor()
        query = """
            UPDATE libros 
            SET isbn = %s, titulo = %s, autor = %s, anio_publicacion = %s, editorial = %s, copias_totales = %s, copias_disponibles = %s
            WHERE id_libro = %s
        """
        cursor.execute(query, (isbn, titulo, autor, anio, editorial, copias, copias, id_libro))
        conexion.commit()
    except Error as error:
        print(f"Error al modificar el libro: {error}")
    finally:
        cursor.close()
        conexion.close()


def eliminar_libro(id_libro):
    """Elimina lógicamente o físicamente un libro por su ID."""
    conexion = conectar()
    if conexion is None:
        return
    
    try:
        cursor = conexion.cursor()
        query = "DELETE FROM libros WHERE id_libro = %s"
        cursor.execute(query, (id_libro,))
        conexion.commit()
    except Error as error:
        print(f"Error al eliminar el libro: {error}")
    finally:
        cursor.close()
        conexion.close()


def registrar_prestamo(prestamo):
    """Registra un préstamo y descuenta una copia disponible del libro."""
    conexion = conectar()
    if conexion is None:
        return
    
    try:
        cursor = conexion.cursor()
        
        # Nota: Por defecto asignaremos el id_usuario = 1 si no viene especificado, 
        # ya que tu script SQL tiene usuarios predeterminados.
        id_usuario = 1 
        
        query_prestamo = """
            INSERT INTO prestamos (id_libro, id_usuario, fecha_prestamo, fecha_devolucion, estado)
            VALUES (%s, %s, %s, %s, 'Prestado')
        """
        cursor.execute(query_prestamo, (prestamo.id_libro, id_usuario, prestamo.fecha_prestamo, prestamo.fecha_devolucion))
        
        # Descontar copia
        query_libro = "UPDATE libros SET copias_disponibles = copias_disponibles - 1 WHERE id_libro = %s"
        cursor.execute(query_libro, (prestamo.id_libro,))
        
        conexion.commit()
    except Error as error:
        conexion.rollback()
        print(f"Error al registrar préstamo: {error}")
    finally:
        cursor.close()
        conexion.close()


def obtener_prestamos():
    """Obtiene la lista de todos los préstamos activos e históricos."""
    conexion = conectar()
    if conexion is None:
        return []
    
    try:
        cursor = conexion.cursor(dictionary=True)
        query = """
            SELECT 
                p.id_prestamo, 
                p.id_libro, 
                u.nombre AS usuario, 
                p.fecha_prestamo, 
                p.fecha_devolucion, 
                p.estado
            FROM prestamos p
            INNER JOIN usuarios u ON p.id_usuario = u.id_usuario
        """
        cursor.execute(query)
        resultados = cursor.fetchall()
        return resultados
    except Error as error:
        print(f"Error al obtener préstamos: {error}")
        return []
    finally:
        cursor.close()
        conexion.close()


def registrar_devolucion(id_prestamo):
    """Marca un préstamo como devuelto y devuelve la copia al libro."""
    conexion = conectar()
    if conexion is None:
        return
    
    try:
        cursor = conexion.cursor()
        
        # 1. Obtener el id_libro asociado al préstamo antes de cerrarlo
        cursor.execute("SELECT id_libro FROM prestamos WHERE id_prestamo = %s", (id_prestamo,))
        row = cursor.fetchone()
        if not row:
            print("No se encontró el ID de préstamo especificado.")
            return
        id_libro = row[0]

        # 2. Actualizar estado del préstamo
        query_dev = """
            UPDATE prestamos 
            SET estado = 'Devuelto', fecha_devolucion_real = CURDATE() 
            WHERE id_prestamo = %s
        """
        cursor.execute(query_dev, (id_prestamo,))

        # 3. Sumar de nuevo la copia al libro
        query_lib = "UPDATE libros SET copias_disponibles = copias_disponibles + 1 WHERE id_libro = %s"
        cursor.execute(query_lib, (id_libro,))

        conexion.commit()
    except Error as error:
        conexion.rollback()
        print(f"Error al registrar la devolución: {error}")
    finally:
        cursor.close()
        conexion.close()


# Alias por si el programa principal usa el nombre en ingles.
initialize_db = inicializar_db