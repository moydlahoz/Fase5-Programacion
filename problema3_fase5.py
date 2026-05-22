# Problema 3 - Fase 5
# Auditoria de inventario usando matrices y funciones


# Funcion que calcula cuantas unidades se deben pedir
def calcular_pedido(stock_actual, stock_minimo):
    # Si el stock actual es menor que el stock minimo requerido,
    # se retorna la diferencia entre el minimo y el actual
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual

    # Si el stock actual es suficiente, no se debe pedir nada
    return 0


# Funcion principal del programa
def main():
    # Matriz de inventario
    # Cada fila tiene el formato:
    # [Codigo Articulo, Nombre, Stock Actual, Stock Minimo Requerido]
    inventario = [
        ["A001", "Arroz", 12, 20],
        ["A002", "Aceite", 8, 10],
        ["A003", "Azucar", 15, 15],
        ["A004", "Lentejas", 5, 12],
        ["A005", "Sal", 30, 18],
    ]

    # Titulo del informe
    print("INFORME DE PEDIDO DE INVENTARIO")
    print("--------------------------------")

    # Recorrido de la matriz usando un ciclo
    for articulo in inventario:
        # Se extraen los datos de cada articulo
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        # Se llama a la funcion para calcular la cantidad a pedir
        cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

        # Se imprime el resultado para cada articulo
        print("Codigo:", codigo)
        print("Articulo:", nombre)
        print("Cantidad a pedir:", cantidad_pedir)
        print("--------------------------------")


# Punto de entrada del programa
# Esto permite que main() se ejecute cuando se corre el archivo
if __name__ == "__main__":
    main()
