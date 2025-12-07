from utils.helpers import ( imprimir_titulo, imprimir_exito, imprimir_error,
    validar_input_string, validar_input_num, imprimir_aviso )

from utils.db_manager import ( obtener_productos, registrar_producto, buscar_producto_id, actualizar_productos, eliminar_producto, buscar_producto_texto, reporte_bajo_stock, inicializar_db )
import sys

def mostrar_tabla(productos_a_mostrar=None):
    """
    Obtiene todos los productos de la BD y los muestra en formato de tabla.
    """

    if productos_a_mostrar is None:
        print("\n--- 📋 LISTADO COMPLETO DE PRODUCTOS ---")
        productos = obtener_productos()
    else:
        productos = productos_a_mostrar

        if isinstance(productos, tuple): 
            productos = [productos]

        print("\n--- 🔍 RESULTADOS DE LA BÚSQUEDA ---")

    if not productos:
        print("¡El inventario está vacio! No hay productos para mostrar.")
        return
    
    print("-" * 70)
    print(f"{'ID':<4} | {'NOMBRE':<20} | {'CANTIDAD':<8} | {'PRECIO':<10} | {'CATEGORIA':<15}")
    print("-" * 70)

    for prod in productos:
        id_prod = prod[0]
        nombre = prod[1]
        cantidad = prod[3]
        precio = prod[4]
        categoria = prod[5]

        print(f"{id_prod:<4} | {nombre:<20} | {cantidad:<8} | ${precio:<9.2f} | {categoria:<15}")

    print("-" * 70)

def menu_registrar():
    """
    Guía para ingresar los datos de un nuevo producto.
    """
    
    imprimir_titulo("--- 📝 Registrar Nuevo Producto---")

    nombre = validar_input_string("Nombre: ")
    desc = input("Descripción (opcional): ").strip()
    cantidad = validar_input_num("Cantidad (Stock): ", tipo=int)
    precio = validar_input_num("Precio unitario: ", tipo=float)
    categoria = validar_input_string("Categoria: ")

    print("\n[ Procesando registro... ]")

    if registrar_producto(nombre, desc, cantidad, precio, categoria):
        imprimir_exito("Producto registrado correctamente.")
    else:
        print("❌Error al registrar el producto. Por favor, intente de nuevo.")

def menu_mostrar():
    """
    Muestra la lista de los productos
    """
    imprimir_titulo("Lista de Productos")
    mostrar_tabla()

def menu_actualizar():
    """
    Permite al usuario actualizar un producto existente por su ID, 
    dándole la opción de modificar o conservar cada campo.
    """
    imprimir_titulo("Actualizar Producto")
    menu_mostrar()
    id_prod = validar_input_num("Ingrese el ID del producto a modificar: ", tipo=int)

    producto_actual = buscar_producto_id(id_prod)
    if not producto_actual:
        imprimir_error("Producto no encontrado.")
        return
    
    print("-" * 30)
    print(f"Actualizando: **{producto_actual[1]}** (ID: {id_prod})")
    print("Deje el campo en blanco para conservar el valor actual.")
    print("-" * 30)

    nuevo_nombre = input(f"Nombre [{producto_actual[1]}]: ").strip() or producto_actual[1]
    nuevo_desc = input(f"Descripcion [{producto_actual[2]}]: ").strip() or producto_actual[2]
    nueva_cat = input(f"Categoria [{producto_actual[5]}]: ").strip() or producto_actual[5]

    cant_str = input(f"Cantidad [{producto_actual[3]}]: ").strip()
    nueva_cant = producto_actual[3]
    
    if cant_str:
        try:
            temp_cant = int(cant_str)
            if temp_cant >= 0:
                nueva_cant = temp_cant
            else:
                imprimir_error("La cantidad debe ser un número no negativo.")
        except ValueError:
            imprimir_error("Entrada no valida para Cantidad. Se conservó el valor anterior")

    precio_str = input(f"Precio [{producto_actual[4]}]: ").strip()
    nuevo_precio = producto_actual[4]

    if precio_str:
        try:
            temp_precio = float(precio_str)
            if temp_precio >= 0:
                nuevo_precio = temp_precio
            else:
                imprimir_error("El precio debe ser un numero positivo. Se conserva el valor anterior")
        except ValueError:
            imprimir_error("Entrada no valida para Precio. Se conservó el valor anterior")

    imprimir_aviso("\n[ Procesando actualización... ]")

    if actualizar_productos(id_prod, nuevo_nombre,nuevo_desc, nueva_cant, nuevo_precio, nueva_cat):
        imprimir_exito(f"Producto '{nuevo_nombre}' actualizado.")
    else:
        imprimir_error("No se ha podido actualizar")


def menu_eliminar():
    """
    Permite al usuario eliminar un producto existente por su ID, 
    solicitando una confirmación.
    """
    imprimir_titulo("Eliminar Producto")
    menu_mostrar()

    id_prod = validar_input_num("Ingrese el ID del producto a eliminar: ", tipo=int)

    producto_a_eliminar = buscar_producto_id(id_prod)

    if not producto_a_eliminar:
        imprimir_error(f"El producto con ID {id_prod} no fue encontrado.")
        return
    
    nombre_producto = producto_a_eliminar[1]

    print("-" * 40)
    print(f"Producto encontrado: **{nombre_producto}** (ID: {id_prod})")

    imprimir_aviso("¿Estas seguro de que quiere eliminar el producto? (S/N): ")

    confirmacion = input().strip().upper()

    if confirmacion == 'S':
        if eliminar_producto(id_prod):
            imprimir_exito(f"✅Producto '{nombre_producto}' (ID: {id_prod}) ha sido eliminado")
        else:
            imprimir_error("❌ Error al intentar eliminar el producto")
    else:
        imprimir_aviso("🛑Eliminación ha sido cancelada por el usuario")

def menu_busqueda():
    """
    Muestra un submenú que permite al usuario buscar productos
    por ID o por Nombre.
    """
    imprimir_titulo("🔎 Búsqueda de Productos")
    
    print("1. Buscar por ID")
    print("2. Buscar por Nombre o Categoria")
    print("3. Volver al menú principal" )
    print("-" * 30)

    opcion = input("Ingrese su opcion: ").strip()

    if opcion == "1":

        id_prod = validar_input_num("ID del producto a buscar: ", tipo=int)

        res = buscar_producto_id(id_prod)

        if res:
            imprimir_exito("Producto encontrado: ")
            mostrar_tabla(res)
        else:
            imprimir_error(f"Producto con ID {id_prod} no se encontró.")

    elif opcion == "2":
        termino = validar_input_string("Término de búsqueda: ")

        res = buscar_producto_texto(termino)

        if res:
            mostrar_tabla(res)
        else:
            imprimir_aviso(f"No se encontraron coincidencias para '{termino}'.")

    elif opcion == "3":
        imprimir_aviso("Volviendo al menú principal.")

    else:
        imprimir_error("Opción inválida")

def menu_reporte():
    """
    Permite al usuario generar un reporte de productos cuyo stock
    es igual o inferior a un límite especificado.
    """
    imprimir_titulo("Reporte de Bajo Stock")

    limite = validar_input_num("Ingrese el Limite de stock (ej. 5) para generar el reporte: ", tipo=int)
    
    if limite < 0:
        imprimir_error("El límite de stock no puede ser negativo")
        return
    
    imprimir_aviso(f"\n[ Generando reporte para stock {limite}... ]")
    resultados = reporte_bajo_stock(limite)

    print("-" * 40)

    if resultados:
        imprimir_aviso(f"⚠️ Productos con stock igual o inferior a {limite}: ")
        mostrar_tabla(resultados)
    else:
        imprimir_exito(f"✅ Todos los productos tienen un stock superior a {limite}")

def main():
    inicializar_db()

    while True:
        print("\n" + "="*35)
        print("   GESTIÓN DE INVENTARIO")
        print("="*35)
        print("1. Registrar Producto")
        print("2. Mostrar Todos")
        print("3. Actualizar Producto")
        print("4. Eliminar Producto")
        print("5. Buscar Producto")
        print("6. Reporte Bajo Stock")
        print("7. Salir")

        opcion = input("\nSeleccione una opción: ").strip()

        if opcion == '1':
            menu_registrar()
        elif opcion == '2':
            menu_mostrar()
        elif opcion == '3':
            menu_actualizar()
        elif opcion == '4':
            menu_eliminar()
        elif opcion == '5':
            menu_busqueda()
        elif opcion == '6':
            menu_reporte()
        elif opcion == '7':
            print("Saliendo del sistema...")
            break

        else:
            imprimir_error("Opción no válida, intente nuevamente.")

if __name__ == "__main__":
    main()







