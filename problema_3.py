# PROBLEMA 3: INVENTARIO Y REABASTECIMIENTO
# Fundamentos de Programación - Fase 5

# Matriz con los datos de los artículos:
# [Codigo, Nombre, Stock actual, Stock mínimo requerido]

inventario = [
    ["A001", "Acetaminofen", 20, 50],
    ["A002", "Alcohol", 35, 30],
    ["A003", "Vitamina C", 10, 40],
    ["A004", "Algodon", 60, 25],
    ["A005", "Guantes", 15, 45]
]


# Función para calcular la cantidad exacta que se debe pedir
def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# Función para generar el informe de reabastecimiento
def generar_informe(inventario):
    print("\n==========================================")
    print("   INFORME DE REABASTECIMIENTO")
    print("==========================================")

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_reabastecimiento(
            stock_actual, stock_minimo
        )

        print(f"\nCodigo: {codigo}")
        print(f"Articulo: {nombre}")
        print(f"Stock actual: {stock_actual}")
        print(f"Stock minimo requerido: {stock_minimo}")

        if cantidad_pedir > 0:
            print(f"Cantidad exacta a pedir: {cantidad_pedir}")
            print("Estado: Requiere reabastecimiento")
        else:
            print("Cantidad exacta a pedir: 0")
            print("Estado: Stock suficiente")


# Programa principal
def main():
    generar_informe(inventario)


# Ejecutar el programa
if __name__ == "__main__":
    main()


   



   

