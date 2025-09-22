import sqlite3

# Crea una conexión a la base de datos SQLite
def create_connection(db_name: str):
    
    connection = None
    try:
        connection = sqlite3.connect(db_name)
        connection.execute("PRAGMA foreign_keys = ON;")  # Activa las claves foráneas
        print(f"Conexión exitosa a {db_name}")
    except sqlite3.Error as e:
        print(f"Error al conectar con la base de datos: {e}")
    return connection


#Ejecuta un archivo .sql completo (schema.sql)
def execute_script(connection, script_path: str):
    
    try:
        with open(script_path, "r", encoding="utf-8") as sql_file:
            sql_script = sql_file.read()
        
        with connection:
            connection.executescript(sql_script)
            print(f"Script {script_path} ejecutado con éxito.")
    except Exception as e:
        print(f"Error al ejecutar el script {script_path}: {e}")


if __name__ == "__main__":
    # Ruta de la base de datos y del esquema
    db_path = "db/sales.db"
    schema_path = "db/schema.sql"

    conn = create_connection(db_path)
    if conn:
        execute_script(conn, schema_path)
        conn.close()