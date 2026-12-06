
"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022) - UNAD
Estudiante: Adrián David Cujia Pérez
Grupo: 213022_70

Problema 3: Reabastecimiento de inventario.
Cada fila de la matriz tiene el formato:
[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]

El programa determina, para cada artículo, la cantidad exacta que se debe
pedir para alcanzar el stock mínimo requerido.
"""


inventario = [
    ["A001", "Arroz 500 g",        12, 30],
    ["A002", "Aceite 1 L",         25, 20],
    ["A003", "Azúcar 1 kg",         8, 15],
    ["A004", "Café 250 g",         40, 40],
    ["A005", "Leche 1 L",           3, 24],
    ["A006", "Panela",             10,  5],
]



def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Retorna cuántas unidades se deben pedir de un artículo.

    Si el stock actual es menor que el mínimo requerido, se pide la
    diferencia (stock mínimo - stock actual). En otro caso se pide 0.
    """
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad



def mostrar_informe(matriz):
    """Recorre la matriz y muestra la cantidad a pedir por artículo."""
    print("=" * 62)
    print("        INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 62)
    print(f"{'Código':<8}{'Artículo':<18}{'Actual':>8}{'Mínimo':>8}{'A pedir':>10}")
    print("-" * 62)

    total_unidades = 0
    articulos_a_pedir = 0

    for fila in matriz:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

        print(f"{codigo:<8}{nombre:<18}{stock_actual:>8}{stock_minimo:>8}{cantidad:>10}")

        total_unidades = total_unidades + cantidad
        if cantidad > 0:
            articulos_a_pedir = articulos_a_pedir + 1

    print("-" * 62)
    print(f"Artículos que necesitan reabastecimiento: {articulos_a_pedir}")
    print(f"Total de unidades a pedir: {total_unidades}")
    print("=" * 62)



mostrar_informe(inventario)
