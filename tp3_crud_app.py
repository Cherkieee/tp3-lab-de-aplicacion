import mysql.connector
from mysql.connector import errorcode

# --- Configuración de la Base de Datos (¡MODIFICAR ESTO!) ---
# Usa los datos de tu BD en Clever Cloud [cite: 85, 92]
DB_CONFIG = {
    'user': 'TU_USUARIO',
    'password': 'TU_PASSWORD',
    'host': 'TU_HOST.clever-cloud.com',
    'database': 'TU_BASE_DE_DATOS'
}

# --- Funciones de Conexión y Operaciones ---

def get_db_connection():
    """Establece y devuelve una conexión a la base de datos."""
    try:
        # Usa la librería mysql-connector-python 
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except mysql.connector.Error as err:
        if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            print("❌ Error de conexión: Usuario o contraseña incorrectos.")
        elif err.errno == errorcode.ER_BAD_DB_ERROR:
            print("❌ Error de conexión: La base de datos no existe.")
        else:
            print(f"❌ Error de conexión: {err}")
        return None

# --- Operaciones CRUD para 'libros' (Tabla 1) ---

def insertar_libro(conn):
    """Crea (C) un registro en la tabla libros[cite: 102]."""
    try:
        titulo = input("Título del libro: ")
        autor = input("Autor del libro: ")
        # Insertar registros en al menos 2 tablas [cite: 102]
        sql = "INSERT INTO libros (titulo, autor) VALUES (%s, %s)"
        cursor = conn.cursor()
        cursor.execute(sql, (titulo, autor))
        conn.commit()
        print(f"✅ Libro '{titulo}' insertado correctamente.")
    except Exception as e:
        print(f"❌ Error al insertar libro: {e}")

def listar_libros(conn):
    """Lee (R) los registros de la tabla libros[cite: 102]."""
    try:
        # Listar registros de al menos 2 tablas [cite: 102]
        sql = "SELECT id, titulo, autor, estado FROM libros"
        cursor = conn.cursor()
        cursor.execute(sql)
        libros = cursor.fetchall()

        print("\n--- Listado de Libros ---")
        if not libros:
            print("No hay libros registrados.")
            return

        print(f"{'ID':<4} | {'Título':<30} | {'Autor':<20} | {'Estado':<10}")
        print("-" * 68)
        for id, titulo, autor, estado in libros:
            print(f"{id:<4} | {titulo:<30} | {autor:<20} | {estado:<10}")

    except Exception as e:
        print(f"❌ Error al listar libros: {e}")

def actualizar_libro(conn):
    """Actualiza (U) un registro en la tabla libros[cite: 104]."""
    listar_libros(conn)
    try:
        # Actualizar registros en al menos 1 tabla [cite: 104]
        libro_id = int(input("Ingrese el ID del libro a actualizar: "))
        nuevo_estado = input("Nuevo estado (e.g., 'Disponible', 'Prestado'): ")

        sql = "UPDATE libros SET estado = %s WHERE id = %s"
        cursor = conn.cursor()
        cursor.execute(sql, (nuevo_estado, libro_id))
        conn.commit()

        if cursor.rowcount > 0:
            print(f"✅ Libro ID {libro_id} actualizado correctamente a estado '{nuevo_estado}'.")
        else:
            print(f"⚠️ No se encontró el libro con ID {libro_id}.")
    except ValueError:
        print("Entrada inválida. Asegúrese de ingresar un número para el ID.")
    except Exception as e:
        print(f"❌ Error al actualizar libro: {e}")

def eliminar_libro(conn):
    """Borra (D) un registro en la tabla libros[cite: 105]."""
    listar_libros(conn)
    try:
        # Eliminar registros en al menos 1 tabla [cite: 105]
        libro_id = int(input("Ingrese el ID del libro a ELIMINAR: "))
        sql = "DELETE FROM libros WHERE id = %s"
        cursor = conn.cursor()
        cursor.execute(sql, (libro_id,))
        conn.commit()

        if cursor.rowcount > 0:
            print(f"✅ Libro ID {libro_id} eliminado correctamente.")
        else:
            print(f"⚠️ No se encontró el libro con ID {libro_id}.")
    except ValueError:
        print("Entrada inválida. Asegúrese de ingresar un número para el ID.")
    except Exception as e:
        print(f"❌ Error al eliminar libro: {e}")

# --- Operaciones CRUD para 'usuarios' (Tabla 2) ---

def insertar_usuario(conn):
    """Crea (C) un registro en la tabla usuarios[cite: 102]."""
    try:
        nombre = input("Nombre del usuario: ")
        email = input("Email del usuario: ")

        # Insertar registros en al menos 2 tablas [cite: 102]
        sql = "INSERT INTO usuarios (nombre, email) VALUES (%s, %s)"
        cursor = conn.cursor()
        cursor.execute(sql, (nombre, email))
        conn.commit()
        print(f"✅ Usuario '{nombre}' insertado correctamente.")
    except Exception as e:
        print(f"❌ Error al insertar usuario: {e}")

def listar_usuarios(conn):
    """Lee (R) los registros de la tabla usuarios[cite: 102]."""
    try:
        # Listar registros de al menos 2 tablas [cite: 102]
        sql = "SELECT id, nombre, email FROM usuarios"
        cursor = conn.cursor()
        cursor.execute(sql)
        usuarios = cursor.fetchall()

        print("\n--- Listado de Usuarios ---")
        if not usuarios:
            print("No hay usuarios registrados.")
            return

        print(f"{'ID':<4} | {'Nombre':<30} | {'Email':<30}")
        print("-" * 66)
        for id, nombre, email in usuarios:
            print(f"{id:<4} | {nombre:<30} | {email:<30}")

    except Exception as e:
        print(f"❌ Error al listar usuarios: {e}")


# --- Menú Principal y Lógica de la Aplicación ---

def mostrar_menu():
    """Muestra el menú interactivo[cite: 95, 120]."""
    print("\n" + "="*40)
    print("=== Sistema de Gestión de Biblioteca ===") # Ejemplo de menú [cite: 121]
    print("="*40)
    print("1. Listar libros")      # [cite: 122]
    print("2. Agregar libro")      # [cite: 123]
    print("3. Actualizar libro")   # [cite: 124]
    print("4. Eliminar libro")     # [cite: 125]
    print("----------------------------------------")
    print("5. Listar usuarios")    # [cite: 126]
    print("6. Agregar usuario")    # [cite: 127]
    print("0. Salir")              # [cite: 128]
    print("="*40)
    return input("Seleccione una opción: ")

def main():
    """Función principal de la aplicación de consola."""
    conn = get_db_connection()
    if not conn:
        print("\nNo se pudo establecer la conexión a la base de datos. Saliendo...")
        return

    while True:
        opcion = mostrar_menu()

        if opcion == '1':
            listar_libros(conn)
        elif opcion == '2':
            insertar_libro(conn)
        elif opcion == '3':
            actualizar_libro(conn)
        elif opcion == '4':
            eliminar_libro(conn)
        elif opcion == '5':
            listar_usuarios(conn)
        elif opcion == '6':
            insertar_usuario(conn)
        elif opcion == '0':
            print("\nCerrando la conexión y saliendo del sistema.")
            break
        else:
            print("Opción no válida. Intente de nuevo.")

    conn.close() # Asegura que la conexión se cierre

if __name__ == "__main__":
    main()
