# ============================================================
# models.py
# SISTEMA DE GESTIÓN DE BIBLIOTECA
# Compañero 2: Clases, objetos, préstamos y validaciones
# ============================================================

from datetime import datetime, timedelta


# ============================================================
# 1. CLASE LIBRO
# ============================================================

class Libro:

    def __init__(
        self,
        isbn,
        titulo,
        autor,
        anio_publicacion,
        editorial,
        version_biblica,
        tipo_modelo,
        idioma,
        copias_totales,
        copias_disponibles
    ):

        self.isbn = isbn
        self.titulo = titulo
        self.autor = autor
        self.anio_publicacion = anio_publicacion
        self.editorial = editorial
        self.version_biblica = version_biblica
        self.tipo_modelo = tipo_modelo
        self.idioma = idioma
        self.copias_totales = copias_totales
        self.copias_disponibles = copias_disponibles


    # --------------------------------------------------------
    # Comprobar disponibilidad
    # --------------------------------------------------------

    def esta_disponible(self):

        return self.copias_disponibles > 0


    # --------------------------------------------------------
    # Prestar una copia
    # --------------------------------------------------------

    def prestar(self):

        if self.copias_disponibles <= 0:
            raise ValueError(
                "No hay copias disponibles de este libro."
            )

        self.copias_disponibles -= 1


    # --------------------------------------------------------
    # Devolver una copia
    # --------------------------------------------------------

    def devolver(self):

        if self.copias_disponibles >= self.copias_totales:
            raise ValueError(
                "Todas las copias ya están disponibles."
            )

        self.copias_disponibles += 1


    # --------------------------------------------------------
    # Mostrar información
    # --------------------------------------------------------

    def mostrar_informacion(self):

        return (
            f"ISBN: {self.isbn}\n"
            f"Título: {self.titulo}\n"
            f"Autor: {self.autor}\n"
            f"Año: {self.anio_publicacion}\n"
            f"Editorial: {self.editorial}\n"
            f"Versión: {self.version_biblica}\n"
            f"Tipo: {self.tipo_modelo}\n"
            f"Idioma: {self.idioma}\n"
            f"Copias disponibles: "
            f"{self.copias_disponibles}/{self.copias_totales}"
        )


# ============================================================
# 2. CLASE USUARIO
# ============================================================

class Usuario:

    def __init__(
        self,
        nombre,
        telefono="",
        email="",
        id_usuario=None
    ):

        self.id_usuario = id_usuario
        self.nombre = nombre
        self.telefono = telefono
        self.email = email


    def mostrar_informacion(self):

        return (
            f"Nombre: {self.nombre}\n"
            f"Teléfono: {self.telefono}\n"
            f"Email: {self.email}"
        )


# ============================================================
# 3. CLASE PRESTAMO
# ============================================================

class Prestamo:

    def __init__(
        self,
        libro,
        usuario,
        dias_prestamo=7,
        id_prestamo=None
    ):

        self.id_prestamo = id_prestamo

        self.libro = libro
        self.usuario = usuario

        self.fecha_prestamo = datetime.now()

        self.fecha_devolucion = (
            self.fecha_prestamo
            + timedelta(days=dias_prestamo)
        )

        self.fecha_devolucion_real = None

        self.estado = "Prestado"


    # --------------------------------------------------------
    # Registrar préstamo
    # --------------------------------------------------------

    def registrar_prestamo(self):

        if self.estado != "Prestado":
            raise ValueError(
                "El préstamo no se encuentra activo."
            )

        self.libro.prestar()

        return True


    # --------------------------------------------------------
    # Registrar devolución
    # --------------------------------------------------------

    def registrar_devolucion(self):

        if self.estado == "Devuelto":
            raise ValueError(
                "Este préstamo ya fue devuelto."
            )

        self.libro.devolver()

        self.fecha_devolucion_real = datetime.now()

        self.estado = "Devuelto"

        return True


    # --------------------------------------------------------
    # Comprobar si está atrasado
    # --------------------------------------------------------

    def esta_atrasado(self):

        if self.estado == "Devuelto":
            return False

        return datetime.now() > self.fecha_devolucion


    # --------------------------------------------------------
    # Mostrar información del préstamo
    # --------------------------------------------------------

    def mostrar_informacion(self):

        return (
            f"Usuario: {self.usuario.nombre}\n"
            f"Libro: {self.libro.titulo}\n"
            f"Fecha préstamo: "
            f"{self.fecha_prestamo.strftime('%d/%m/%Y')}\n"
            f"Fecha devolución: "
            f"{self.fecha_devolucion.strftime('%d/%m/%Y')}\n"
            f"Estado: {self.estado}"
        )