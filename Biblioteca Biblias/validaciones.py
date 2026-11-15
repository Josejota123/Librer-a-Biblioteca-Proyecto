# -*- coding: utf-8 -*-

def validar_isbn(isbn):

    isbn = str(isbn).strip()

    if not isbn:
        raise ValueError("El ISBN no puede estar vacío.")

    return isbn


def validar_anio(anio):

    if not isinstance(anio, int) or anio <= 0:
        raise ValueError("El año debe ser un número positivo.")

    return anio


def validar_copias(copias):

    if not isinstance(copias, int) or copias < 0:
        raise ValueError("La cantidad de copias no puede ser negativa.")

    return copias


def validar_texto(texto, campo="Texto"):

    if not isinstance(texto, str) or not texto.strip():
        raise ValueError(f"{campo} no puede estar vacío.")

    return texto.strip()