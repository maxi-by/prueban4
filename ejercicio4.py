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
productos = {
    'E001': ['Arduino Uno', 'microcontroladores', 'placa', 'Arduino', True, 'TechSupply'],
    'E002': ['Resistencia 1k', 'pasivos', 'resistencia', 'Generic', False, 'ElecParts'],
    'E003': ['Sensor Ultrasonido', 'sensores', 'HC-SR04', 'ElecBrick', True, 'RoboShop'],
}
inventario = {
    'E001': [25000, 10],
    'E002': [100, 500],
    'E003': [3500, 25],
}
def stock_tipo(tipo_componente, inventario, productos):
    total = 0
    for clave in productos:
        if productos[clave][2].lower() == tipo_componente.lower():
            total += inventario[clave][1]
    print(f"El total de unidades disponibles es: {total}")
def busqueda_precio(p_min, p_max, inventario, productos):
    resultados = []
    for clave in inventario:
        precio = inventario[clave][0]
        stock = inventario[clave][1]
        if (precio >= p_min and precio <= p_max and stock > 0):
            producto = productos[clave][0]
            resultados.append(producto)
    if len(resultados) == 0:
        print("No hay productos en ese rango de precios.")
    else:
        print("-- Productos encontrados --")
        resultados.sort()
        for producto in resultados:
            print(f"- {producto}")
def buscar_codigo(codigo, inventario):
    for clave in inventario:
        if clave.upper() == codigo.upper():
            return True
    return False
def actualizar_precio(codigo, nuevo_precio, inventario):
    codigo = codigo.upper()
    if buscar_codigo(codigo, inventario):
        inventario[codigo][0] = nuevo_precio
        return True
    return False
def validar_codigo(codigo):
    if codigo.strip() != "":
        return True
    else:
        return False
def validar_descripcion(descripcion):
    if descripcion.strip() != "":
        return True
    else:
        return False
def validar_categoria(categoria):
    if categoria.strip() != "":
        return True
    else:
        return False
def validar_tipo_componente(tipo_componente):
    if tipo_componente.strip() != "":
        return True
    else:
        return False
def validar_fabricante(fabricante):
    if fabricante.strip() != "":
        return True
    else:
        return False
def validar_es_digital(es_digital):
    if es_digital == "s" or es_digital == "n":
        return True
    else:
        return False
def validar_proveedor(proveedor):
    if proveedor.strip() != "":
        return True
    else:
        return False
def validar_precio(precio):
    if precio > 0:
        return True
    else:
        return False
def validar_stock(stock):
    if stock >= 0:
        return True
    else:
        return False
def agregar_componente(codigo, descripción, categoría, tipo_componente, fabricante, es_digital, proveedor, precio, stock, inventario, productos):
    if buscar_codigo(codigo, inventario):
        return False
    else:
        if es_digital == "s":
            es_digital_bool = True
        else:
            es_digital_bool = False
        productos[codigo.upper()] = [descripción,codigo,categoría,tipo_componente,fabricante,es_digital_bool,proveedor]
        inventario[codigo.upper()] = [precio, stock]
        return True
def eliminar_componente(codigo, inventario, productos):
    if buscar_codigo(codigo, inventario):
        productos.pop(codigo)
        inventario.pop(codigo)
        return True
    return False
