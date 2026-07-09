def mostrar_menu():
    print("""========== MENÚ PRINCIPAL ==========
1. Stock por tipo de componente
2. Búsqueda de componentes por rango de precio
3. Actualizar precio de componente
4. Agregar componente
5. Eliminar componente
6. Salir
====================================""")
def leer_opcion():
    while True:
        try:
            opc = int(input("Seleccione una opcion: "))
        except ValueError:
            print("Error: El valor ingresado debe ser un numero entero")
        else:
            if opc >= 1 and opc <= 6:
                return opc
            else:
                print("Error: El valor ingresado debe estar entre 1-6")
