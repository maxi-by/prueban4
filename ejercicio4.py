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
            producto = productos[clave][0] + "--" + clave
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
def agregar_componente(codigo, descripcion, categoria, tipo_componente, fabricante, es_digital, proveedor, precio, stock, inventario, productos):
    if buscar_codigo(codigo, inventario):
        return False
    else:
        if es_digital == "s":
            es_digital_bool = True
        else:
            es_digital_bool = False
        productos[codigo.upper()] = [descripcion,categoria,tipo_componente,fabricante,es_digital_bool,proveedor]
        inventario[codigo.upper()] = [precio, stock]
        return True
def eliminar_componente(codigo, inventario, productos):
    if buscar_codigo(codigo, inventario):
        productos.pop(codigo)
        inventario.pop(codigo)
        return True
    return False
def main():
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
    while True:
        mostrar_menu()
        opc = leer_opcion()
        match opc:
            case 1:
                tipo_componente = input("Ingrese el tipo de componente: ")
                stock_tipo(tipo_componente, inventario, productos)
            case 2:
                try:
                    p_min = int(input("Ingrese el precio minimo: "))
                    p_max = int(input("Ingrese el precio maximo: "))
                    busqueda_precio(p_min, p_max, inventario, productos)
                except ValueError:
                    print("Debe ingresar valores enteros")
            case 3:
                while True:
                    codigo = input("Ingese el codigo del componente: ")
                    try:
                        precio = int(input("Ingrese el nuevo precio: "))
                        if actualizar_precio(codigo, precio, inventario):
                            print("Precio actualizado")
                        else:
                            print("El código no existe")
                    except ValueError:
                        print("Error: El precio debe ser un numero entero")
                    continuar = input("¿Desea actualizar otro precio (s/n)?:")
                    if continuar != "s":
                        break
            case 4:
                codigo = input("Ingrese el codigo del componente: ")
                if not validar_codigo(codigo) or buscar_codigo(codigo, inventario):
                    print("Error: Debe ingresar un codigo o este mismo ya existe")
                    continue
                descripcion = input("Ingrese la descripcion del componente: ")
                if not validar_descripcion(descripcion):
                    print("Error: Debe ingresar la descripcion del componente")
                    continue
                categoria = input("Ingrese la categoria del componente: ")
                if not validar_categoria(categoria):
                    print("Error: Debe ingresar la categoria del producto")
                    continue
                tipo_componente = input("Ingrese el tipo de componente del producto: ")
                if not validar_tipo_componente(tipo_componente):
                    print("Error: debe ingresar el tipo de componente del producto (cable,placa,resistencia,etc)")
                    continue
                fabricante = input("Ingrese el fabricante del producto: ")
                if not validar_fabricante(fabricante):
                    print("Error: Debe ingresar el fabricante del producto")
                    continue
                es_digital = input("¿Es digital? (s/n): ")
                if not validar_es_digital(es_digital):
                    print("Error: Debe ingresar si el producto es o no digital")
                    continue
                proveedor = input("Ingrese el proveedor del producto: ")
                if not validar_proveedor(proveedor):
                    print("Error: Debe ingresar el proveedor del producto")
                    continue
                try:
                    precio = int(input("Ingrese el precio del producto: "))
                    stock = int(input("Ingrese el stock del producto: "))
                    if validar_precio(precio) and validar_stock(stock):
                        agregar_componente(descripcion, categoria, tipo_componente, fabricante, es_digital, proveedor, precio, stock, inventario, productos)
                        print("Componente agregado")
                    else:
                        print("El código ya existe")
                except ValueError:
                    print("Error: El precio debe ser mayor a 0 y el stock debe ser mayor o igual 0")
            case 5:
                codigo = input("Ingrese el codigo del componente: ")
                if eliminar_componente(codigo, inventario, productos):
                    print("Componente eliminado")
                else:
                    print("El código no existe")
            case 6:
                print("Programa finalizado.")
                break
main()


