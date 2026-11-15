"""
main.py - Sistema de Gestión de Biblioteca por Consola
Responsable: Compañero 3 (menú, interfaz e integración)

CONTRATO DE INTEGRACIÓN:
Este archivo espera que database.py tenga estas funciones:
    inicializar_db()
    registrar_libro(libro)
    obtener_libros()
    buscar_libros(termino)
    buscar_libro_id(id_libro)
    modificar_libro(id_libro, isbn, titulo, autor, anio, editorial, copias)
    eliminar_libro(id_libro)
    registrar_prestamo(prestamo)
    obtener_prestamos()
    registrar_devolucion(id_prestamo)

Y que models.py tenga las clases Libro e Prestamo con estos atributos:
    Libro(isbn, titulo, autor, anio, editorial, copias_disponibles)
    Prestamo(id_libro, usuario, fecha_prestamo, fecha_devolucion)

IMPORTANTE:
Los nombres y parámetros anteriores deben coincidir con los archivos reales
de los compañeros. Como esos archivos aún no fueron compartidos, esta versión
es una base de integración y no se puede garantizar su ejecución conjunta
hasta verificar esos nombres.
"""

import os
from datetime import date, timedelta

from tabulate import tabulate
import database
from models import Libro, Prestamo


# ------------------------- Utilidades de consola -------------------------

def limpiar_pantalla():
    """Limpia la terminal en Windows, Linux o macOS."""
    os.system("cls" if os.name == "nt" else "clear")


def pausar():
    input("\nPresione ENTER para continuar...")


def encabezado(titulo):
    print("\n" + "=" * sixty())
    print(titulo.center(sixty()))
    print("=" * sixty())


def sixty():
    return 60


def pedir_entero(mensaje, minimo=None):
    """Solicita un número entero y valida su rango."""
    while True:
        try:
            valor = int(input(mensaje).strip())
            if minimo is not None and valor < minimo:
                print(f"El valor debe ser mayor o igual que {minimo}.")
                continue
            return valor
        except ValueError:
            print("Entrada inválida. Escriba un número entero.")


def pedir_texto(mensaje):
    """Solicita texto obligatorio."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Este campo no puede quedar vacío.")


def mostrar_tabla(filas, encabezados):
    if not filas:
        print("\nNo hay registros para mostrar.")
        return
    print(tabulate(filas, headers=encabezados, tablefmt="grid"))


# ------------------------- Operaciones de libros -------------------------

def registrar_libro():
    limpiar_pantalla()
    encabezado("REGISTRAR LIBRO")
    try:
        isbn = pedir_texto("ISBN: ")
        titulo = pedir_texto("Título: ")
        autor = pedir_texto("Autor: ")
        anio = pedir_entero("Año de publicación: ", 1)
        if anio > date.today().year:
            raise ValueError("El año no puede ser posterior al año actual.")
        editorial = pedir_texto("Editorial: ")
        copias = pedir_entero("Copias disponibles: ", 0)

        libro = Libro(
            isbn=isbn,
            titulo=titulo,
            autor=autor,
            anio=anio,
            editorial=editorial,
            copias_disponibles=copias
        )
        database.registrar_libro(libro)
        print("\nLibro registrado correctamente.")
    except ValueError as error:
        print(f"\nDato inválido: {error}")
    except Exception as error:
        print(f"\nNo se pudo registrar el libro: {error}")
    pausar()


def listar_libros():
    limpiar_pantalla()
    encabezado("LISTADO DE LIBROS")
    try:
        libros = database.obtener_libros()
        filas = []
        for libro in libros:
            if isinstance(libro, dict):
                filas.append([
                    libro.get("id_libro", libro.get("id", "")),
                    libro.get("isbn", ""),
                    libro.get("titulo", ""),
                    libro.get("autor", ""),
                    libro.get("anio", libro.get("anio_publicacion", "")),
                    libro.get("editorial", ""),
                    libro.get("copias_disponibles", "")
                ])
            else:
                filas.append([
                    getattr(libro, "id_libro", getattr(libro, "id", "")),
                    getattr(libro, "isbn", ""),
                    getattr(libro, "titulo", ""),
                    getattr(libro, "autor", ""),
                    getattr(libro, "anio", getattr(libro, "anio_publicacion", "")),
                    getattr(libro, "editorial", ""),
                    getattr(libro, "copias_disponibles", "")
                ])
        mostrar_tabla(
            filas,
            ["ID", "ISBN", "Título", "Autor", "Año", "Editorial", "Copias"]
        )
    except Exception as error:
        print(f"\nNo se pudieron consultar los libros: {error}")
    pausar()


def buscar_libro():
    limpiar_pantalla()
    encabezado("BUSCAR LIBRO")
    termino = pedir_texto("Escriba el título o autor que desea buscar: ")
    try:
        resultados = database.buscar_libros(termino)
        filas = []
        for libro in resultados:
            if isinstance(libro, dict):
                filas.append([
                    libro.get("id_libro", libro.get("id", "")),
                    libro.get("isbn", ""),
                    libro.get("titulo", ""),
                    libro.get("autor", ""),
                    libro.get("anio", libro.get("anio_publicacion", "")),
                    libro.get("copias_disponibles", "")
                ])
            else:
                filas.append([
                    getattr(libro, "id_libro", getattr(libro, "id", "")),
                    getattr(libro, "isbn", ""),
                    getattr(libro, "titulo", ""),
                    getattr(libro, "autor", ""),
                    getattr(libro, "anio", getattr(libro, "anio_publicacion", "")),
                    getattr(libro, "copias_disponibles", "")
                ])
        mostrar_tabla(filas, ["ID", "ISBN", "Título", "Autor", "Año", "Copias"])
    except Exception as error:
        print(f"\nError durante la búsqueda: {error}")
    pausar()


def modificar_libro():
    limpiar_pantalla()
    encabezado("MODIFICAR LIBRO")
    try:
        id_libro = pedir_entero("ID del libro que desea modificar: ", 1)
        actual = database.buscar_libro_id(id_libro)
        if not actual:
            print("\nNo existe un libro con ese ID.")
            pausar()
            return

        print("\nIngrese los nuevos datos del libro:")
        isbn = pedir_texto("Nuevo ISBN: ")
        titulo = pedir_texto("Nuevo título: ")
        autor = pedir_texto("Nuevo autor: ")
        anio = pedir_entero("Nuevo año: ", 1)
        if anio > date.today().year:
            raise ValueError("El año no puede ser posterior al año actual.")
        editorial = pedir_texto("Nueva editorial: ")
        copias = pedir_entero("Nuevas copias disponibles: ", 0)

        database.modificar_libro(
            id_libro, isbn, titulo, autor, anio, editorial, copias
        )
        print("\nLibro modificado correctamente.")
    except ValueError as error:
        print(f"\nDato inválido: {error}")
    except Exception as error:
        print(f"\nNo se pudo modificar el libro: {error}")
    pausar()


def eliminar_libro():
    limpiar_pantalla()
    encabezado("ELIMINAR LIBRO")
    try:
        id_libro = pedir_entero("ID del libro que desea eliminar: ", 1)
        libro = database.buscar_libro_id(id_libro)
        if not libro:
            print("\nNo existe un libro con ese ID.")
            pausar()
            return

        if isinstance(libro, dict):
            titulo = libro.get("titulo", "Sin título")
        else:
            titulo = getattr(libro, "titulo", "Sin título")

        print(f"\nLibro seleccionado: {titulo}")
        confirmacion = input("¿Confirma que desea eliminarlo? (S/N): ").strip().upper()
        if confirmacion == "S":
            database.eliminar_libro(id_libro)
            print("\nLibro eliminado correctamente.")
        else:
            print("\nEliminación cancelada.")
    except Exception as error:
        print(f"\nNo se pudo eliminar el libro: {error}")
    pausar()


# ------------------------- Operaciones de préstamos -------------------------

def registrar_prestamo():
    limpiar_pantalla()
    encabezado("REGISTRAR PRÉSTAMO")
    try:
        id_libro = pedir_entero("ID del libro: ", 1)
        usuario = pedir_texto("Nombre del usuario: ")
        dias = pedir_entero("Duración del préstamo en días: ", 1)

        libro = database.buscar_libro_id(id_libro)
        if not libro:
            print("\nNo existe un libro con ese ID.")
            pausar()
            return

        if isinstance(libro, dict):
            disponibles = int(libro.get("copias_disponibles", 0))
        else:
            disponibles = int(getattr(libro, "copias_disponibles", 0))

        if disponibles <= 0:
            print("\nNo hay copias disponibles para préstamo.")
            pausar()
            return

        fecha_prestamo = date.today()
        fecha_devolucion = fecha_prestamo + timedelta(days=dias)

        prestamo = Prestamo(
            id_libro=id_libro,
            usuario=usuario,
            fecha_prestamo=fecha_prestamo,
            fecha_devolucion=fecha_devolucion
        )
        database.registrar_prestamo(prestamo)
        print("\nPréstamo registrado correctamente.")
        print(f"Fecha de préstamo: {fecha_prestamo.strftime('%d/%m/%Y')}")
        print(f"Fecha de devolución: {fecha_devolucion.strftime('%d/%m/%Y')}")
    except ValueError as error:
        print(f"\nDato inválido: {error}")
    except Exception as error:
        print(f"\nNo se pudo registrar el préstamo: {error}")
    pausar()


def listar_prestamos():
    limpiar_pantalla()
    encabezado("LISTADO DE PRÉSTAMOS")
    try:
        prestamos = database.obtener_prestamos()
        filas = []
        for prestamo in prestamos:
            if isinstance(prestamo, dict):
                filas.append([
                    prestamo.get("id_prestamo", prestamo.get("id", "")),
                    prestamo.get("id_libro", ""),
                    prestamo.get("usuario", prestamo.get("nombre_usuario", "")),
                    prestamo.get("fecha_prestamo", ""),
                    prestamo.get("fecha_devolucion", ""),
                    prestamo.get("estado", "Activo")
                ])
            else:
                filas.append([
                    getattr(prestamo, "id_prestamo", ""),
                    getattr(prestamo, "id_libro", ""),
                    getattr(prestamo, "usuario", ""),
                    getattr(prestamo, "fecha_prestamo", ""),
                    getattr(prestamo, "fecha_devolucion", ""),
                    getattr(prestamo, "estado", "Activo")
                ])
        mostrar_tabla(
            filas,
            ["ID préstamo", "ID libro", "Usuario", "Fecha préstamo", "Devolución", "Estado"]
        )
    except Exception as error:
        print(f"\nNo se pudieron consultar los préstamos: {error}")
    pausar()


def registrar_devolucion():
    limpiar_pantalla()
    encabezado("REGISTRAR DEVOLUCIÓN")
    try:
        id_prestamo = pedir_entero("ID del préstamo: ", 1)
        database.registrar_devolucion(id_prestamo)
        print("\nDevolución registrada correctamente.")
    except Exception as error:
        print(f"\nNo se pudo registrar la devolución: {error}")
    pausar()


# ------------------------- Menú principal -------------------------

def mostrar_menu():
    limpiar_pantalla()
    encabezado("SISTEMA DE GESTIÓN DE BIBLIOTECA")
    print("1. Registrar libro")
    print("2. Listar libros")
    print("3. Buscar libro por título o autor")
    print("4. Modificar libro")
    print("5. Eliminar libro")
    print("6. Registrar préstamo")
    print("7. Listar préstamos")
    print("8. Registrar devolución")
    print("9. Salir")
    print("=" * sixty())


def main():
    """Punto de entrada del programa."""
    try:
        database.inicializar_db()
    except Exception as error:
        print(f"No se pudo inicializar la base de datos: {error}")
        print("Verifique la función inicializar_db() en database.py.")
        return

    acciones = {
        "1": registrar_libro,
        "2": listar_libros,
        "3": buscar_libro,
        "4": modificar_libro,
        "5": eliminar_libro,
        "6": registrar_prestamo,
        "7": listar_prestamos,
        "8": registrar_devolucion,
    }

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-9): ").strip()

        if opcion == "9":
            print("\nGracias por utilizar el sistema. ¡Hasta pronto!")
            break
        elif opcion in acciones:
            acciones[opcion]()
        else:
            print("\nOpción inválida. Seleccione un número del 1 al 9.")
            pausar()


if __name__ == "__main__":
    main()
