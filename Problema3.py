
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programacion
# Codigo: 213022
# Fase 5 - Evaluacion Final POA
# Estudiante: Shaira Mariana Gomez
# Problema seleccionado: Problema 3
# Tema: Control de inventario y reabastecimiento

# PROBLEMA 3: CONTROL DE INVENTARIO Y REABASTECIMIENTO

# Funcion para calcular la cantidad que se debe pedir
def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# Matriz con los datos de los articulos
inventario = [
    [101, "Cuadernos", 5, 10],
    [102, "Lapices", 20, 10],
    [103, "Borradores", 3, 8],
    [104, "Reglas", 12, 10],
    [105, "Colores", 4, 15]
]


# Mostrar el informe de inventario
print("========================================")
print("       INFORME DE INVENTARIO")
print("========================================")

# Recorrer cada articulo de la matriz
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Calcular la cantidad que se debe pedir
    cantidad = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    # Mostrar los resultados
    print("----------------------------------------")
    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a pedir:", cantidad)

    if cantidad > 0:
        print("Estado: Necesita reabastecimiento")
    else:
        print("Estado: Stock suficiente")

print("----------------------------------------")
print("       FIN DEL INFORME")
print("========================================")

