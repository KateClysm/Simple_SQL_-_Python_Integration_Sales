import pandas as pd
import random
from pathlib import Path
from datetime import datetime, timedelta

# Directorio data
data_dir = Path(__file__).resolve().parent.parent.parent / "data"
data_dir.mkdir(parents=True, exist_ok=True)

# Categories
def generate_categories_csv(categories_path, n=None):
    if n is None:
        print("No se ingresaron los parámetros necesarios para generar categorías.")
        return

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

# Cities
def generate_cities_csv(cities_path):
    # Ciudades de la provincia de Buenos Aires
    cities = [
        "La Plata", "Mar del Plata", "Bahía Blanca", "Tandil", "San Nicolás",
        "Olavarría", "Pergamino", "Necochea", "Chivilcoy", "Junín", "San Pedro",
        "Campana", "Morón", "Merlo", "Quilmes", "Avellaneda", "Lomas de Zamora",
        "Tigre", "San Isidro", "Vicente López", "José C. Paz", "Florencio Varela",
        "Pilar", "Lanús", "Escobar", "Ezeiza", "Ituzaingó", "San Fernando", "Berazategui",
        "Almirante Brown"
    ]
    df = pd.DataFrame({
        "CityID": range(1, len(cities)+1),
        "CityName": cities
    })
    df.to_csv(cities_path, index=False)
    print(f"{len(cities)} ciudades generadas en {cities_path}")

# PaymentMethods
def generate_payment_methods_csv(payment_methods_path):
    methods = ["Credit Card", "Debit Card", "Cash", "Bank Transfer", "Digital Wallet"]
    df = pd.DataFrame({
        "PaymentMethodID": range(1, len(methods)+1),
        "MethodName": methods
    })
    df.to_csv(payment_methods_path, index=False)
    print(f"{len(methods)} métodos de pago generados en {payment_methods_path}")

# Customers
def generate_customers_csv(customers_path,n=None, cities_path=None):
    if n is None:
        print("No se ingresaron los parámetros necesarios para generar clientes.")
        return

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
    cities_df = pd.read_csv(cities_path)
    cities = cities_df["CityName"].tolist()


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

# EmployeeTypes
def generate_employee_types_csv(employees_types_path):
    types = ["SalesPerson", "Manager", "Marketing", "Boss"]
    df = pd.DataFrame({
        "EmployeeTypeID": range(1, len(types)+1),
        "Position": types
    })
    df.to_csv(employees_types_path, index=False)
    print(f"{len(types)} tipos de empleado generados en {employees_types_path}")

# Employees
def generate_employees_csv(employees_path, n=None):
    if n is None:
        print("No se ingresaron los parámetros necesarios para generar empleados.")
        return

    first_names = [
        "Alberto", "Beatriz", "Cesar", "Diana", "Eduardo", "Fabiana", "Gustavo", "Helena",
        "Ignacio", "Jimena", "Kevin", "Leticia", "Mauricio", "Natalia", "Octavio", "Patricia",
        "Rafael", "Silvia", "Tomás", "Verónica", "Walter", "Yolanda", "Zulema", "Bruno",
        "Camilo", "Daniela", "Esteban", "Fernanda", "Gonzalo", "Hugo"
    ]
    last_names = [
        "Acosta", "Bellido", "Castillo", "Delgado", "Escobar", "Figueroa", "Gallardo", "Herrera",
        "Ibarra", "Juarez", "Keller", "Lozano", "Molina", "Novoa", "Ochoa", "Paz", "Quintero",
        "Ramos", "Salazar", "Tapia", "Urrutia", "Valle", "Wong", "Ximenez", "Yanez", "Zambrano"
    ]

    start_date = datetime(2015, 1, 1)
    end_date = datetime(2025, 8, 31)
    used_emails = set()
    email_counter = 1
    data = []

    for employee_id in range(1, n + 1):
        fn = random.choice(first_names)
        ln = random.choice(last_names)
        email_base = f"{fn.lower()}.{ln.lower()}"
        email = f"{email_base}{email_counter}@company.com"

        while email in used_emails:
            email_counter += 1
            email = f"{email_base}{email_counter}@company.com"

        used_emails.add(email)
        email_counter += 1

        phone = f"{random.randint(100000000, 999999999)}"
        random_days = random.randint(0, (end_date - start_date).days)
        hire = start_date + timedelta(days=random_days)
        hire_str = hire.strftime("%Y-%m-%d")

        employee_type_id = random.randint(1, 4)
        data.append([employee_id, fn, ln, hire_str, email, phone, None, employee_type_id])

    df = pd.DataFrame(data, columns=[
        "EmployeeID", "FirstName", "LastName", "HireDate", "Email", "Phone", "ReportsTo", "EmployeeTypeID"
    ])

    for i, row in df.iterrows():
        emp_type = row["EmployeeTypeID"]
        if emp_type == 1:  # SalesPerson
            managers = df[df["EmployeeTypeID"] == 2]["EmployeeID"].tolist()
            df.at[i, "ReportsTo"] = random.choice(managers) if managers else None
        elif emp_type in [2, 3]:  # Manager o Marketing
            bosses = df[df["EmployeeTypeID"] == 4]["EmployeeID"].tolist()
            df.at[i, "ReportsTo"] = random.choice(bosses) if bosses else None
        elif emp_type == 4:  # Boss
            df.at[i, "ReportsTo"] = None

    df.to_csv(employees_path, index=False)
    print(f"{n} empleados generados en {employees_path}")

# EmployeesStores
def generate_employees_stores_csv(employees_stores_path, n_stores, employees_path=None, stores_path=None):
    employees_path = employees_path or (data_dir / "employees.csv")
    stores_path = stores_path or (data_dir / "stores.csv")

    employees_df = pd.read_csv(employees_path)
    stores_df = pd.read_csv(stores_path)

    data = []

    # Agrupar tiendas por ciudad
    stores_by_city = stores_df.groupby("CityName")["StoreID"].apply(list).to_dict()

    for _, row in employees_df.iterrows():
        emp_id = row["EmployeeID"]
        emp_type = row["EmployeeTypeID"]

        if emp_type == 4:  # Boss
            stores = list(range(1, n_stores + 1))

        elif emp_type in [2, 1]:  # Manager o SalesPerson
            # Elegir una ciudad al azar
            city = random.choice(list(stores_by_city.keys()))
            city_stores = stores_by_city[city]
            # Máximo 3 tiendas en la misma ciudad
            n_assignments = random.randint(1, min(3, len(city_stores)))
            stores = random.sample(city_stores, n_assignments)

        elif emp_type == 3:  # Marketing
            # Puede trabajar en varias tiendas de distintas ciudades
            n_assignments = random.randint(1, n_stores)
            stores = random.sample(range(1, n_stores + 1), n_assignments)

        for store_id in stores:
            data.append([emp_id, store_id])

    df = pd.DataFrame(data, columns=["EmployeeID", "StoreID"])
    df.to_csv(employees_stores_path, index=False)
    print(f"Relaciones empleados-tiendas generadas en {employees_stores_path}")


# Stores
def generate_stores_csv(stores_path, n=None, cities_path=None):
    if n is None:
        print("No se ingresaron los parámetros necesarios para generar stores.")
        return

    cities_df = pd.read_csv(cities_path)
    cities = cities_df["CityName"].tolist()

    suffixes = ["Center", "Store", "Shop", "Point", "Hub", "Outlet", "Corner", "World"]
    data = []

    for i in range(1, n+1):
        city = random.choice(cities)
        name = f"{random.choice(suffixes)} {i} - {city}"
        data.append([i, name, city])

    df = pd.DataFrame(data, columns=["StoreID", "StoreName", "CityName"])
    df.to_csv(stores_path, index=False)
    print(f"{n} stores generadas en {stores_path}")

# SalesPersons
def generate_salespersons_csv(salespersons_path, n_employees, percent_sales=0.3):
    total_salespersons = int(n_employees * percent_sales)
    salespersons = random.sample(range(1, n_employees + 1), total_salespersons)
    df = pd.DataFrame({"EmployeeID": salespersons})
    df.to_csv(salespersons_path, index=False)
    print(f"{total_salespersons} vendedores generados en {salespersons_path}")

# Generar Sales
def generate_sales_csv(
    sales_path,
    n=None,
    n_customers=None,
    n_employees=None,
    n_stores=None,
    salespersons_path=None,
    employees_path=None
):
    if n is None or n_customers is None or n_employees is None or n_stores is None:
        print("No se ingresaron los parámetros necesarios para generar ventas.")
        return

    employees_df = pd.read_csv(employees_path)
    salespersons_df = pd.read_csv(salespersons_path)
    payment_methods_df = pd.read_csv(data_dir / "payment_methods.csv")

    hire_dates = dict(zip(employees_df["EmployeeID"], employees_df["HireDate"]))
    payment_methods = payment_methods_df["PaymentMethodID"].tolist()
    salespersons = salespersons_df["EmployeeID"].tolist()

    data = []
    for i in range(1, n + 1):
        employee_id = random.choice(salespersons)
        hire_date = datetime.strptime(hire_dates[employee_id], "%Y-%m-%d")
        start_date = max(hire_date, datetime(2015, 1, 1))
        end_date = datetime(2025, 8, 31)
        sale_date = start_date + timedelta(days=random.randint(0, (end_date - start_date).days))

        customer_id = random.randint(1, n_customers)
        store_id = random.randint(1, n_stores)
        payment_method_id = random.choice(payment_methods)

        data.append([
            i,
            sale_date.strftime("%Y-%m-%d"),
            customer_id,
            employee_id,
            store_id,
            payment_method_id
        ])

    df = pd.DataFrame(data, columns=[
        "SaleID", "SaleDate", "CustomerID", "EmployeeID", "StoreID", "PaymentMethodID"
    ])
    df.to_csv(sales_path, index=False)
    print(f"{n} ventas generadas en {sales_path}")

# SalesProducts
def generate_sales_products_csv(sales_products_path, n_sales, products_path):
    products_df = pd.read_csv(products_path)
    product_prices = dict(zip(products_df["ProductID"], products_df["Price"]))

    data = []
    for sale_id in range(1, n_sales + 1):
        num_products = random.randint(1, 3)
        for _ in range(num_products):
            product_id = random.choice(list(product_prices.keys()))
            price = product_prices[product_id]
            discount = random.choice([0, 5, 10, 15, 20])
            qty = random.randint(1, 5)
            total = round(qty * price * (1 - discount / 100), 2)
            data.append([sale_id, product_id, qty, price, discount, total])

    df = pd.DataFrame(data, columns=[
        "SaleID", "ProductID", "QuantitySold", "Price", "Discount", "TotalAmount"
    ])
    df.to_csv(sales_products_path, index=False)
    print(f"{n_sales} registros de productos vendidos generados en {sales_products_path}")

# Generar Products
def generate_products_csv(products_path, n=None, n_categories=None):
    if n is None or n_categories is None:
        print("No se ingresaron los parámetros necesarios para generar productos.")
        return

    product_types = ["Pro", "Basic", "Advanced", "Gaming", "Ultra", "Mini", "Max", "Edition", "Plus", "Elite"]
    brands = [
        "Acer", "Asus", "Apple", "Dell", "HP", "Lenovo", "MSI", "Razer", "Samsung",
        "Logitech", "Corsair", "HyperX", "Kingston", "Seagate", "WD", "Intel",
        "AMD", "Gigabyte", "EVGA", "TP-Link", "Microsoft", "Canon", "Epson", "Sony", "Panasonic"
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
        quantity_per_unit = random.randint(5, 50)
        price = round(random.uniform(50, 3000), 2)
        units_in_stock = random.randint(10, 100)
        units_in_order = random.randint(0, 20)

        data.append([i, name, quantity_per_unit, price, units_in_stock, units_in_order, category_id])

    df = pd.DataFrame(data, columns=["ProductID", "Name", "QuantityPerUnit", "Price", "UnitsInStock", "UnitsInOrder", "CategoryID"])
    df.to_csv(products_path, index=False)
    print(f"{n} productos generados en {products_path}")




if __name__ == "__main__":
    # Paths
    categories_path = data_dir / "categories.csv"
    cities_path = data_dir / "cities.csv"
    payment_methods_path = data_dir / "payment_methods.csv"
    customers_path = data_dir / "customers.csv"
    employee_types_path = data_dir / "employee_types.csv"
    employees_path = data_dir / "employees.csv"
    stores_path = data_dir / "stores.csv"
    employees_stores_path = data_dir / "employees_stores.csv"
    salespersons_path = data_dir / "salespersons.csv"
    sales_path = data_dir / "sales.csv"
    sales_products_path = data_dir / "sales_products.csv"
    products_path = data_dir / "products.csv"

    n_categories = 30
    n_customers = 5000
    n_products = 300
    n_employees = 250
    n_stores = 30
    n_sales = 10000

    # Generación de datos
    generate_categories_csv(categories_path, n_categories)
    generate_cities_csv(cities_path)
    generate_payment_methods_csv(payment_methods_path)
    generate_employee_types_csv(employee_types_path)
    generate_products_csv(products_path, n_products, n_categories)
    generate_customers_csv(customers_path, n_customers)
    generate_employees_csv(employees_path, n_employees, n_employee_types=4)
    generate_stores_csv(stores_path, cities_path, n_stores)
    generate_employees_stores_csv(employees_stores_path, employees_path, n_stores)
    generate_salespersons_csv(salespersons_path, n_employees)

    generate_sales_csv(
        sales_path,
        n=n_sales,
        n_customers=n_customers,
        n_employees=n_employees,
        n_stores=n_stores,
        salespersons_path=salespersons_path,
        employees_path=employees_path
    )

    generate_sales_products_csv(sales_products_path, n_sales, n_products)