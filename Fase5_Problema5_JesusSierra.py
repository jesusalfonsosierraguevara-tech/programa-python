# Fase 5 - Evaluación Final POA
# Problema 5: Horas semanales
# Calcula el total de horas semanales por recurso y clasifica su jornada.

# Umbral de horas semanales para considerar sobretiempo
UMBRAL = 40

# Matriz: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
horas = [
    ["Ana",    8, 9, 8, 10, 8],
    ["Carlos", 9, 9, 9, 9, 9],
    ["Lucía",  8, 8, 8, 8, 8],
    ["Pedro",  7, 8, 6, 9, 7],
]


def calcular_jornada(fila):
    """Recibe la fila de un recurso y devuelve (total de horas, clasificación)."""
    # Suma de las horas de lunes a viernes (posiciones 1 a 5)
    total = fila[1] + fila[2] + fila[3] + fila[4] + fila[5]

    # Más de 40 horas es sobretiempo; 40 o menos es horario estándar
    if total > UMBRAL:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


# Programa principal: recorre la matriz y muestra el informe
for fila in horas:
    total, clasificacion = calcular_jornada(fila)
    print(fila[0], "-", total, "horas -", clasificacion)
