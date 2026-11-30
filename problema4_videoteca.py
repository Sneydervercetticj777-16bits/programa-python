# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 4: Videoteca digital

Estudiante: Sneyder Caceres Jimenez

Descripción:
    Una videoteca digital guarda su catálogo en una matriz con el formato
    [Título, Año de lanzamiento, Calificación (1 a 10), Género].
    El programa cuenta cuántos títulos cumplen, al mismo tiempo, con:
        - Calificación mayor o igual a un umbral definido.
        - Año de lanzamiento mayor o igual a un año límite establecido.
"""

# ---------------------------------------------------------------
# 1. DATOS INICIALES
# ---------------------------------------------------------------
# Matriz con 8 títulos (el problema pide mínimo 7).
# Cada fila: [Título, Año de lanzamiento, Calificación, Género]
catalogo = [
    ["Oppenheimer", 2023, 8.5, "Drama"],
    ["Parásitos", 2019, 8.5, "Suspenso"],
    ["Interstellar", 2014, 8.7, "Ciencia ficción"],
    ["Barbie", 2023, 7.0, "Comedia"],
    ["Coco", 2017, 8.4, "Animación"],
    ["Avatar", 2009, 7.9, "Ciencia ficción"],
    ["Joker", 2019, 8.4, "Drama"],
    ["Cars 2", 2011, 6.1, "Animación"],
]

# Criterios definidos (constantes)
UMBRAL_CALIFICACION = 8.0   # calificación mínima
ANIO_LIMITE = 2015          # año de lanzamiento mínimo

# Posiciones de cada dato dentro de una fila de la matriz
POS_TITULO = 0
POS_ANIO = 1
POS_CALIFICACION = 2
POS_GENERO = 3


# ---------------------------------------------------------------
# 2. MÓDULO (FUNCIÓN)
# ---------------------------------------------------------------
def contar_titulos(matriz, umbral, anio_limite):
    """Cuenta los títulos que cumplen AMBOS criterios a la vez.

    Parámetros:
        matriz       -> lista de listas con el catálogo
        umbral       -> calificación mínima (>=)
        anio_limite  -> año de lanzamiento mínimo (>=)
    Retorna:
        Un número entero con la cantidad de títulos que cumplen.
    """
    contador = 0
    for fila in matriz:
        if fila[POS_CALIFICACION] >= umbral and fila[POS_ANIO] >= anio_limite:
            contador = contador + 1
    return contador


# ---------------------------------------------------------------
# 3. PROGRAMA PRINCIPAL
# ---------------------------------------------------------------
print("=" * 60)
print("VIDEOTECA DIGITAL - CATÁLOGO")
print("=" * 60)
print(f"{'Título':<15}{'Año':<8}{'Calif.':<9}{'Género'}")
print("-" * 60)
for fila in catalogo:
    print(f"{fila[POS_TITULO]:<15}{fila[POS_ANIO]:<8}"
          f"{fila[POS_CALIFICACION]:<9}{fila[POS_GENERO]}")

print()
print("Criterios aplicados:")
print(f"  - Calificación >= {UMBRAL_CALIFICACION}")
print(f"  - Año de lanzamiento >= {ANIO_LIMITE}")

total = contar_titulos(catalogo, UMBRAL_CALIFICACION, ANIO_LIMITE)

print()
print("=" * 60)
print(f"Total de títulos que cumplen ambos criterios: {total}")
print("=" * 60)
