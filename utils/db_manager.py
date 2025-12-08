import sqlite3
from .helpers import imprimir_error
from base_datos import NOMBRE_BD, TABLE_NOMBRE

def conectar_db():
    return sqlite3.connect(NOMBRE_BD)

SQL_INSERT_PRODUCTO = f"""
INSERT INTO {TABLE_NOMBRE} 
(nombre, descripcion, cantidad, precio, categoria) VALUES (?, ?, ?, ?, ?)
"""


def inicializar_db():
    """inicializa base de datos"""
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            sql_create_table = f'''
            CREATE TABLE IF NOT EXISTS {TABLE_NOMBRE} (id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT NOT NULL, descripcion TEXT, cantidad INTEGER NOT NULL, precio REAL NOT NULL, categoria TEXT
            )
            '''
            cursor.execute(sql_create_table)
            conn.commit()
            print(f"Base de datos '{TABLE_NOMBRE}' inicializado correctamente")

    except sqlite3.Error as e:
        imprimir_error(f"Ocurrió un error inesperado durante la inicialización de la base de datos: {e}")

def registrar_producto(nombre, descripcion, cantidad, precio, categoria):
    '''Registra un nuevo producto en la base de datos en el inventario.
    Arg:
    nombre, descripcion, cantidad, precio, categoria de productos
    '''
    try:
        cantidad = int(cantidad)
        precio = float(precio)
    except ValueError:
        imprimir_error("Validacion fallida: Cantidad y Precio deben ser números válidos")
        return False
    
    if cantidad <= 0 or precio < 0:
        imprimir_error("Validación fallida: La cantidad debe ser positiva y el precio no negativo.")
        return False
    
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()

            datos_producto = (nombre, descripcion, cantidad, precio, categoria)
            cursor.execute(SQL_INSERT_PRODUCTO, datos_producto)

            conn.commit()
            return True
        
    except sqlite3.Error as e:
        imprimir_error(f"Error de base de datos al ingresar el producto nuevo: {e}")
        return False
    
    except Exception as e:
        imprimir_error(f"Error inesperado al intentar registrar el producto: {e}")
        return False
    
def obtener_productos():
    '''Consulta y devuelve todos los productos ingresados de la tabla inventario'''
    SQL_SELECT_ALL = f"SELECT id, nombre, descripcion, cantidad, precio, categoria FROM {TABLE_NOMBRE}"

    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_ALL)

            productos = cursor.fetchall()

            return productos
        
    except sqlite3.Error as e:
        imprimir_error(f"Error de base de datos al obtener los productos: {e}")
        return []
    
    except Exception as e:
        imprimir_error(f"Error inesperado al intentar obtener los productos: {e}")

        return []
    
def buscar_producto_id(id_prod):
    """
    Buscar producto por id
    Arg:
    id_prod: Numero de id de productos
    """
    try:
        id_prod = int(id_prod)
    except ValueError:
        imprimir_error("Error: El ID de producto debe ser un numero entero válido.")
        return None
        
    SQL_ID = f"SELECT * FROM {TABLE_NOMBRE} WHERE id = ?"

    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_ID, (id_prod,))

            return cursor.fetchone()
            
    except sqlite3.Error as e:
        imprimir_error(f"Error de base de datos al buscar por ID: {e}")
        return None
    
def buscar_producto_texto(termino):
    '''
    Busca productos por coincidencia parcial en Nombre o Categoría.
    Arg:
        termino: Valor para la busqueda de producto
    '''
    if not termino:
        imprimir_error("El término de busqueda no puede estar vacío.")
        return []
    
    SQL_TEXTO = f"""
    SELECT id, nombre, descripcion, cantidad, precio, categoria 
    FROM {TABLE_NOMBRE} 
    WHERE nombre LIKE ? COLLATE NOCASE OR categoria LIKE ? COLLATE NOCASE
    """
    
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()

            parametro = f"%{termino}%"

            cursor.execute(SQL_TEXTO, (parametro, parametro))

            return cursor.fetchall()
    except sqlite3.Error as e:
        imprimir_error(f"Error de base de datos al buscar por texto: {e}")
        return []
    
    except Exception as e:
        imprimir_error(f"Error inesperado al buscar por texto: {e}")
        return []
    
def actualizar_productos(id_prod, nombre, descripcion, cantidad, precio, categoria):
    """
    Actualiza los datos del producto que desea el usuario.
    Arg:
    id_prod, nombre, descripcion, precio, categoria 
    """
    try:
        id_prod = int(id_prod)
        cantidad = int(cantidad)
        precio = float(precio)
    except ValueError:
        imprimir_error("Validación fallida: ID, Cantidad y Precio deben ser números válidos.")
        return False
    
    if cantidad < 0 or precio < 0 or id_prod <= 0:
        imprimir_error("Validacion fallida: El ID, la cantidad y el precio no pueden ser negativos.")
        return False
    
    SQL_UPDATE = f"""
UPDATE {TABLE_NOMBRE}
SET nombre = ?,
    descripcion = ?,
    cantidad = ?,
    precio = ?,
    categoria = ?
WHERE id = ?
"""
    
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()

            datos_actualizados = (nombre, descripcion, cantidad, precio, categoria, id_prod)

            cursor.execute(SQL_UPDATE, datos_actualizados)

            if cursor.rowcount == 0:
                print(f"Advertencia: No se encontró ningún producto con ID {id_prod} para actualizar.")
                return False
            conn.commit()
            return True
        
    except sqlite3.Error as e:
        imprimir_error(f"Error de base de datos al actualizar el producto: {e}")
        return False
    
    except Exception as e:
        imprimir_error(f"Error inesperado al intentar actualizar el producto: {e}")
        return False
    
def eliminar_producto(id_prod):
    """
    Elimina el producto que desea el usuario, a partir del id que debe ser numerico.
    Arg:
    id_prod: El valor debe ser numerico
    """
    try:
        id_prod = int(id_prod)
    except ValueError:
        imprimir_error("Validacion fallida: El ID debe ser un numero entero válido.")
        return False
    
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(f"DELETE FROM {TABLE_NOMBRE} WHERE id = ?", (id_prod,))
            if cursor.rowcount > 0:
                conn.commit()
                return True
            return False
    except sqlite3.Error as e:
        imprimir_error(f"Error al eliminar: {e}")
        return False
    
def reporte_bajo_stock(limite):
    '''
    Consulta y devuelve los productos con una cantidad igual o inferior al límite especificado.
    Arg:
    limite: Valor que indica el usuario. Debe ser numerico
    '''
    try:
        limite = int(limite)
        if limite < 0:
            imprimir_error("Validacion fallida: El limite deber ser un numero entero.")
            return []
    except ValueError:
        imprimir_error("Validacion fallida: El limite debe ser un número entero valido")
        return []

    SQL_SELECT_BAJO_STOCK = f"""
    SELECT id, nombre, descripcion, cantidad, precio, categoria
    FROM {TABLE_NOMBRE}
    WHERE cantidad <= ?
    ORDER BY cantidad ASC
    """

    try:
        with conectar_db() as conn:
            cursor = conn.cursor()

            cursor.execute(SQL_SELECT_BAJO_STOCK, (limite,))

            productos = cursor.fetchall()

            if not productos:
                print(f"No se encontraron productos con cantidad igual o inferior a {limite}.")

            return productos
        
    except sqlite3.Error as e:
        imprimir_error(f"Error de base de datos al obtener productos bajo stock: {e}")
        return []
    
    except Exception as e:
        imprimir_error(f"Error inesperado al intentar obtener productos bajo stock: {e}")
        return []

