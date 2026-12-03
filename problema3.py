# Yexica Alejandra Martinez Rodriguez
# Fundamentos de Programacion
# Fase 5 - Evaluacion Final POA
# Problema 3 - Reabastecimiento de inventario

# Matriz de inventario
inventario = [
    ["001", "Nevera", 3, 5],
    ["002", "Lavadora", 4, 4],
    ["003", "Televisor", 2, 6],
    ["004", "Ventilador", 8, 5],
    ["005", "Estufa", 1, 4]
]

# Funcion para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar el informe de inventario
print("INFORME DE REABASTECIMIENTO")
print("-------------------------------")

for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    print(nombre, "- Cantidad a pedir:", cantidad)
