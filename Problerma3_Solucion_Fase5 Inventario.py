# ----------------------
# MÓDULO / FUNCIÓN
# ----------------------
def calcular_cantidad_pedido(stock_actual, stock_minimo):
    """
    Determina la cantidad que se debe pedir de un artículo.
    Si el stock actual es menor que el mínimo, devuelve la diferencia.
    Si es mayor o igual, devuelve 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# ----------------------
# PROGRAMA PRINCIPAL
# ----------------------

# Paso 1: Crear la matriz con al menos 5 artículos
# Formato: [Código, Nombre, Stock actual, Stock mínimo]
inventario = [
    ["ART001", "Carpetas", 15, 20],
    ["ART002", "Lápices", 30, 25],
    ["ART003", "Cuadernos", 8, 15],
    ["ART004", "Borradores", 12, 10],
    ["ART005", "Sacapuntas", 5, 10]
]

# Paso 2: Mostrar informe de artículos y cantidades a pedir
print("=" * 50)
print("      INFORME DE REABASTECIMIENTO")
print("=" * 50)
print(f"{'Artículo':<20} {'Cantidad a pedir':>15}")
print("-" * 50)

# Recorrer la matriz y usar la función para cada artículo
for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    
    cantidad = calcular_cantidad_pedido(stock_actual, stock_minimo)
    
    print(f"{nombre:<20} {cantidad:>15}")

print("=" * 50)
print("Proceso finalizado correctamente.")
