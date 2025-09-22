import sqlite3
import pandas as pd
from pathlib import Path

# Definir directorio data fuera de src
data_dir = Path(__file__).resolve().parent.parent / "data"

# Carga un CSV dentro de una tabla existente
def load_csv_to_db(connection, csv_name, table_name):
    try:
        csv_path = data_dir / csv_name
        df = pd.read_csv(csv_path)
        df.to_sql(table_name, connection, if_exists="append", index=False)
        print(f"Datos cargados en la tabla {table_name} desde {csv_path}")
    except Exception as e:
        print(f"Error al cargar {csv_name} en {table_name}: {e}")


if __name__ == "__main__":
    db_path = Path(__file__).resolve().parent.parent / "db" / "sales.db"
    conn = sqlite3.connect(db_path)

    # Cargar datos en orden
    load_csv_to_db(conn, "categories.csv", "Categories")
    load_csv_to_db(conn, "products.csv", "Products")
    load_csv_to_db(conn, "customers.csv", "Customers")
    load_csv_to_db(conn, "employees.csv", "Employees")
    load_csv_to_db(conn, "stores.csv", "Stores")
    load_csv_to_db(conn, "sales.csv", "Sales")

    conn.close()