# ============================================================
# Fase 5 - Evaluación Final POA - Problema 4: Videoteca digital
# Curso: Fundamentos de Programación (213022) - UNAD
# Estudiante: Samir Andres Pastran Montes
# ============================================================

# ---------- Datos iniciales (matriz) ----------

catalogo = [
    ["Interestelar",          2014, 9, "Ciencia ficción"],
    ["El Padrino",            1972, 10, "Drama"],
    ["Coco",                  2017, 8, "Animación"],
    ["Parásitos",             2019, 9, "Suspenso"],
    ["Titanic",               1997, 7, "Romance"],
    ["Avatar: El camino del agua", 2022, 7, "Ciencia ficción"],
    ["Oppenheimer",           2023, 9, "Drama"],
    ["Toy Story",             1995, 8, "Animación"],
]


CALIFICACION_MINIMA = 8   # umbral de calificación
ANIO_LIMITE = 2015        # año límite de lanzamiento


def contar_titulos(matriz, calificacion_minima, anio_limite):
    """Cuenta los títulos que cumplen ambos criterios a la vez"""
    contador = 0
    for fila in matriz:
        anio = fila[1]
        calificacion = fila[2]
        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador = contador + 1
    return contador



print("=" * 60)
print("        CATÁLOGO DE LA VIDEOTECA DIGITAL")
print("=" * 60)
print(f"{'Título':<28}{'Año':<8}{'Calif.':<8}{'Género'}")
print("=" * 60)
for fila in catalogo:
    print(f"{fila[0]:<28}{fila[1]:<8}{fila[2]:<8}{fila[3]}")
print("=" * 60)

total = contar_titulos(catalogo, CALIFICACION_MINIMA, ANIO_LIMITE)

print(f"Criterios: calificacion >= {CALIFICACION_MINIMA} y año >= {ANIO_LIMITE}")
print(f"Número total de títulos que cumplen los criterios: {total}")
print("=" * 60)