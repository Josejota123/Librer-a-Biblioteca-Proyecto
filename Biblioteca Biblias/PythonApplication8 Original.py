# -*- coding: utf-8 -*-
# 
# from models import Libro, Usuario, Prestamo
from validaciones import (
    validar_isbn,
    validar_anio,
    validar_copias,
    validar_texto
)

from modelos.libro import Libro
from modelos.usuario import Usuario
from modelos.prestamo import Prestamo

try:

    # ============================
    # CREAR LIBRO
    # ============================

    libro = Libro(
        isbn=validar_isbn("BIB-001"),
        titulo=validar_texto(
            "Santa Biblia Reina-Valera",
            "Título"
        ),
        autor="Varios",
        anio_publicacion=validar_anio(1960),
        editorial="Sociedades Bíblicas",
        version_biblica="RVR1960",
        tipo_modelo="Estándar",
        idioma="Español",
        copias_totales=validar_copias(5),
        copias_disponibles=validar_copias(5)
    )


    # ============================
    # CREAR USUARIO
    # ============================

    usuario = Usuario(
        nombre="José Rondón",
        telefono="809-555-0101",
        email="jose@biblioteca.com"
    )


    # ============================
    # MOSTRAR LIBRO
    # ============================

    print("\n--- INFORMACIÓN DEL LIBRO ---")

    print(libro.mostrar_informacion())


    # ============================
    # CREAR PRÉSTAMO
    # ============================

    prestamo = Prestamo(
        libro=libro,
        usuario=usuario,
        dias_prestamo=7
    )

    prestamo.registrar_prestamo()


    print("\n--- PRÉSTAMO REGISTRADO ---")

    print(prestamo.mostrar_informacion())


    print(
        "\nCopias disponibles después del préstamo:",
        libro.copias_disponibles
    )


    # ============================
    # DEVOLVER LIBRO
    # ============================

    prestamo.registrar_devolucion()


    print("\n--- DEVOLUCIÓN REGISTRADA ---")

    print(
        "Estado:",
        prestamo.estado
    )

    print(
        "Copias disponibles:",
        libro.copias_disponibles
    )


# ============================================================
# MANEJO DE ERRORES
# ============================================================

except ValueError as error:

    print("\nERROR:", error)


except Exception as error:

    print(
        "\nOcurrió un error inesperado:",
        error
    )
