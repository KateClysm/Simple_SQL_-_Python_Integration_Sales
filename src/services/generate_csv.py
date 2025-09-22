import pandas as pd
import random
from pathlib import Path
from datetime import datetime, timedelta


# Definir directorio data
data_dir = Path(__file__).resolve().parent.parent.parent / "data"
data_dir.mkdir(parents=True, exist_ok=True)


# Generar Categories
def generate_categories_csv(n=None):
    if n is None:
        print("No se ingresaron los parámetros necesarios para generar categorías.")
        return

    categories_path = data_dir / "categories.csv"
    category_base = [
        "Laptops", "Desktops", "Monitors", "Keyboards", "Mice", "Headsets",
        "Printers", "Webcams", "External Hard Drives", "USB Hubs",
        "Networking", "Graphic Cards", "Processors", "Motherboards",
        "Power Supplies", "Cooling Fans", "Speakers", "Cables", "Docking Stations",
        "Laptop Bags", "SSD Drives", "RAM", "Microphones", "Gaming Chairs",
        "Projectors", "Smartphones", "Tablets", "VR Devices", "Software", "Accessories"
    ]
    categories = category_base[:n]
    df = pd.DataFrame({
        "CategoryID": range(1, n+1),
        "CategoryName": categories
    })
    df.to_csv(categories_path, index=False)
    print(f"{n} categorías generadas en {categories_path}")



# Generar Products
def generate_products_csv(n=None, n_categories=None):
    if n is None or n_categories is None:
        print("No se ingresaron los parámetros necesarios para generar productos.")
        return

    products_path = data_dir / "products.csv"
    product_types = ["Pro", "Basic", "Advanced", "Gaming", "Ultra", "Mini", "Max", "Edition", "Plus", "Elite"]
    brands = [
        "Acer", "Asus", "Apple", "Dell", "HP", "Lenovo", "MSI", "Razer", "Samsung","Logitech", "Corsair", "HyperX", "Kingston", "Seagate", 
        "WD", "Intel", "AMD", "Gigabyte", "EVGA", "TP-Link", "Microsoft", "Canon", "Epson", "Sony", "Panasonic"
    ]
    data = []
    used_names = set()

    for i in range(1, n+1):
        category_id = random.randint(1, n_categories)
        while True:
            name = f"{random.choice(brands)} {random.choice(product_types)} {random.randint(100,999)}"
            if name not in used_names:
                used_names.add(name)
                break
        qty = random.randint(5,50)
        price = random.randint(50,3000)
        data.append([i, name, qty, price, category_id])
    
    df = pd.DataFrame(data, columns=["ProductID","Name","QuantityPerUnit","Price","CategoryID"])
    df.to_csv(products_path, index=False)
    print(f"{n} productos generados en {products_path}")



# Generar Customers
def generate_customers_csv(n=None):
    if n is None:
        print("No se ingresaron los parámetros necesarios para generar clientes.")
        return

    customers_path = data_dir / "customers.csv"
    first_names = [
        "Juan", "Ana", "Luis", "Maria", "Carlos", "Lucia", "Jorge", "Sofia", "Diego", "Valentina","Martin", "Florencia", "Federico", "Camila", "Sebastian", 
        "Paula", "Gabriel", "Julieta","Ignacio", "Agustina", "Matias", "Carolina", "Alejandro", "Mariana", "Nicolas", "Micaela","Diego", "Vanesa", "Lorena",
        "Fernando", "Daniela", "Cristian", "Rocio", "Pablo", "Soledad","Ricardo", "Gabriela", "Ezequiel", "Emiliano", "Veronica", "Santiago", "Melina"
    ]
    last_names = [
        "Perez", "Gonzalez", "Rodriguez", "Lopez", "Martinez", "Fernandez", "Gomez", "Diaz", "Vega", "Santos","Torres", "Ramirez", "Alvarez", "Jimenez", 
        "Morales", "Castro", "Rojas", "Silva", "Mendoza", "Cruz","Ortiz", "Gutierrez", "Ramos", "Nunez", "Dominguez", "Serrano", "Vargas", "Paredes", 
        "Flores", "Medina"
    ]
    cities = [
        "Buenos Aires", "Cordoba", "Rosario", "Mendoza", "La Plata", "Mar del Plata","Salta", "Tucuman", "Neuquen", "Bariloche", "Santa Fe", "San Juan", 
        "Posadas","Resistencia", "Corrientes", "Parana", "San Salvador de Jujuy", "Formosa", "Rio Gallegos"
    ]
    used_emails = set()
    data = []
    for i in range(1, n+1):
        fn = random.choice(first_names)
        ln = random.choice(last_names)
        email_base = f"{fn.lower()}.{ln.lower()}"
        email = f"{email_base}{i}@gmail.com"

        # Se fija si el email ya está en el conjunto used_emails.
        # Si ya existe, entra al while y cambia el número (i) para generar un email distinto.
        # Esto evita que dos clientes distintos terminen con el mismo correo.
        while email in used_emails:
            i += 1
            email = f"{email_base}{i}@gmail.com"
        used_emails.add(email)
        phone = f"{random.randint(100000000,999999999)}"
        city = random.choice(cities)
        data.append([i, fn, ln, email, phone, city])
    
    df = pd.DataFrame(data, columns=["CustomerID","FirstName","LastName","Email","Phone","City"])
    df.to_csv(customers_path, index=False)
    print(f"{n} clientes generados en {customers_path}")



# Generar Employees
def generate_employees_csv(n=None):
    if n is None:
        print("No se ingresaron los parámetros necesarios para generar empleados.")
        return

    employees_path = data_dir / "employees.csv"
    first_names = [
        "Alberto", "Beatriz", "Cesar", "Diana", "Eduardo", "Fabiana", "Gustavo", "Helena", "Ignacio", "Jimena", "Kevin", "Leticia", "Mauricio", "Natalia",
        "Octavio", "Patricia","Rafael", "Silvia", "Tomás", "Verónica", "Walter", "Yolanda", "Zulema", "Bruno","Camilo", "Daniela", "Esteban", "Fernanda", 
        "Gonzalo", "Hugo"
    ]
    last_names = [
        "Acosta", "Bellido", "Castillo", "Delgado", "Escobar", "Figueroa", "Gallardo", "Herrera","Ibarra", "Juarez", "Keller", "Lozano", "Molina", "Novoa", 
        "Ochoa", "Paz", "Quintero", "Ramos", "Salazar", "Tapia", "Urrutia", "Valle", "Wong", "Ximenez", "Yanez", "Zambrano"
    ]
    positions = ["Vendedor", "Cajero", "Soporte Técnico", "Gerente", "Marketing", "Supervisor", "Administrador"]
    
    # Rango de fechas válido
    start_date = datetime(2015, 1, 1)
    end_date = datetime(2025, 8, 31)
    
    used_emails = set()
    data = []
    for i in range(1, n+1):
        fn = random.choice(first_names)
        ln = random.choice(last_names)
        pos = random.choice(positions)
        
        # Generar fecha aleatoria dentro del rango
        random_days = random.randint(0, (end_date - start_date).days)
        hire = start_date + timedelta(days=random_days)
        hire_str = hire.strftime("%Y-%m-%d")
        
        # Email único
        email_base = f"{fn.lower()}.{ln.lower()}"
        email = f"{email_base}{i}@company.com"
        while email in used_emails:
            i += 1
            email = f"{email_base}{i}@company.com"
        used_emails.add(email)
        
        phone = f"{random.randint(100000000,999999999)}"
        data.append([i, fn, ln, pos, hire_str, email, phone])
    
    df = pd.DataFrame(data, columns=["EmployeeID","FirstName","LastName","Position","HireDate","Email","Phone"])
    df.to_csv(employees_path, index=False)
    print(f"{n} empleados generados en {employees_path}")



# Generar Stores
def generate_stores_csv(n=None):
    if n is None:
        print("No se ingresaron los parámetros necesarios para generar stores.")
        return

    stores_path = data_dir / "stores.csv"
    cities = [
        "Buenos Aires", "Cordoba", "Rosario", "Mendoza", "La Plata", "Mar del Plata", "Salta", "Tucuman", "Neuquen", "Bariloche", "Santa Fe", "San Juan", 
        "Posadas","Resistencia", "Corrientes", "Parana", "San Salvador de Jujuy", "Formosa", "Rio Gallegos"
    ]
    suffixes = ["Center", "Store", "Shop", "Point", "Hub", "Outlet", "Corner", "World"]
    data = []
    for i in range(1, n+1):
        city = random.choice(cities)
        name = f"{random.choice(suffixes)} {i} - {city}"
        data.append([i, name, city])
    
    df = pd.DataFrame(data, columns=["StoreID","StoreName","City"])
    df.to_csv(stores_path, index=False)
    print(f"{n} stores generadas en {stores_path}")



# Generar Sales
def generate_sales_csv(n=None, products_path=None, employees_path=None, n_customers=None, n_employees=None, n_stores=None):
    if n is None or n_customers is None or n_employees is None or n_stores is None:
        print("No se ingresaron los parámetros necesarios para generar ventas.")
        return

    sales_path = data_dir / "sales.csv"
    products_path = products_path or (data_dir / "products.csv")  # -> data/products.csv
    employees_path = employees_path or (data_dir / "employees.csv")

    products_df = pd.read_csv(products_path)
    employees_df = pd.read_csv(employees_path)

    product_prices = dict(zip(products_df["ProductID"], products_df["Price"]))  # {ProductID:Price}
    hire_dates = dict(zip(employees_df["EmployeeID"], employees_df["HireDate"]))  # {1: "2017-03-15", 2: "2021-06-10"}

    data = []
    for i in range(1, n+1):
        employee_id = random.randint(1, n_employees)
        hire_date = datetime.strptime(hire_dates[employee_id], "%Y-%m-%d")  # Se busca su HireDate y se convierte a objeto datetime.

        # SaleDate >= HireDate y entre 2015 y ago 2025
        start_date = max(hire_date, datetime(2015, 1, 1))
        end_date = datetime(2025, 8, 31)
        delta_days = (end_date - start_date).days
        sale_date = start_date + timedelta(days=random.randint(0, max(0, delta_days)))

        qty = random.randint(1, 10)
        product_id = random.randint(1, len(product_prices))
        price = product_prices[product_id]
        total = qty * price
        customer_id = random.randint(1, n_customers)
        store_id = random.randint(1, n_stores)

        data.append([
            i,
            sale_date.strftime("%Y-%m-%d"),
            qty,
            total,
            product_id,
            customer_id,
            employee_id,
            store_id
        ])
    
    df = pd.DataFrame(data, columns=[
        "SaleID", "SaleDate", "QuantitySold", "TotalAmount",
        "ProductID", "CustomerID", "EmployeeID", "StoreID"
    ])
    df.to_csv(sales_path, index=False)
    print(f"{n} ventas generadas en {sales_path}")



# Ejecutar todo
if __name__ == "__main__":
    generate_categories_csv(n=30)
    generate_products_csv(n=300, n_categories=30)
    generate_customers_csv(n=5000)
    generate_employees_csv(n=250)
    generate_stores_csv(n=30)
    generate_sales_csv(n=10000, n_customers=5000, n_employees=250, n_stores=30)