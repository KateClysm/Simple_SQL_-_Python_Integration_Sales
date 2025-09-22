import pandas as pd
from pathlib import Path

# Directorio de datos
data_dir = Path(__file__).resolve().parent.parent / "data"

# Cargar CSVs
categories = pd.read_csv(data_dir / "categories.csv")
products   = pd.read_csv(data_dir / "products.csv")
customers  = pd.read_csv(data_dir / "customers.csv")
employees  = pd.read_csv(data_dir / "employees.csv")
stores     = pd.read_csv(data_dir / "stores.csv")
sales      = pd.read_csv(data_dir / "sales.csv")


# Validaciones de consistencia


# Productos → Category
invalid_products = products[~products["CategoryID"].isin(categories["CategoryID"])]
# detiene el programa si hay productos con CategoryID inválido.
assert invalid_products.empty, f"Productos con CategoryID inválido:\n{invalid_products}" 


# Ventas → FK (Product, Customer, Employee, Store)
for col, df, ref_col in [
    ("ProductID", products, "ProductID"),
    ("CustomerID", customers, "CustomerID"),
    ("EmployeeID", employees, "EmployeeID"),
    ("StoreID", stores, "StoreID"),
]:
    invalid_sales = sales[~sales[col].isin(df[ref_col])]
    # Se revisa que cada columna de venta (ProductID, CustomerID, EmployeeID, StoreID) tenga un valor válido en la tabla correspondiente.
    assert invalid_sales.empty, f"Ventas con {col} inválido:\n{invalid_sales}"


# TotalAmount correcto
merged = sales.merge(products[["ProductID", "Price"]], on="ProductID") # trae el Price del producto a la tabla de ventas.
invalid_total = merged[merged["TotalAmount"] != merged["QuantitySold"] * merged["Price"]] # Se calcula QuantitySold * Price y se compara con TotalAmount.
assert invalid_total.empty, f"Ventas con TotalAmount incorrecto:\n{invalid_total}"


# Emails únicos
for df, name in [(customers, "Customers"), (employees, "Employees")]:
    duplicates = df[df.duplicated("Email", keep=False)]
    assert duplicates.empty, f"Emails duplicados en {name}:\n{duplicates}"


# Cantidad y precio positivos
invalid_qty = sales[sales["QuantitySold"] <= 0]
assert invalid_qty.empty, f"Ventas con QuantitySold <= 0:\n{invalid_qty}"

invalid_prices = products[products["Price"] <= 0]
assert invalid_prices.empty, f"Productos con Price <= 0:\n{invalid_prices}"


# Fechas válidas
sales["SaleDate"] = pd.to_datetime(sales["SaleDate"], errors="coerce")
employees["HireDate"] = pd.to_datetime(employees["HireDate"], errors="coerce")

invalid_sales_dates = sales[sales["SaleDate"].isna()]
assert invalid_sales_dates.empty, f"Ventas con SaleDate inválida:\n{invalid_sales_dates}"

invalid_hire_dates = employees[employees["HireDate"].isna()]
assert invalid_hire_dates.empty, f"Empleados con HireDate inválida:\n{invalid_hire_dates}"


# SaleDate >= HireDate
sales_with_hires = sales.merge(employees[["EmployeeID", "HireDate"]], on="EmployeeID")
invalid_sales_hires = sales_with_hires[sales_with_hires["SaleDate"] < sales_with_hires["HireDate"]]
assert invalid_sales_hires.empty, f"Ventas realizadas antes de la contratación del empleado:\n{invalid_sales_hires}"


# Fechas dentro de rango esperado (2015-01-01 → 2025-08-31)
start_date = pd.Timestamp("2015-01-01")
end_date = pd.Timestamp("2025-08-31")

invalid_sale_range = sales[(sales["SaleDate"] < start_date) | (sales["SaleDate"] > end_date)]
assert invalid_sale_range.empty, f"Ventas fuera del rango 2015-01-01 → 2025-08-31:\n{invalid_sale_range}"

invalid_hire_range = employees[(employees["HireDate"] < start_date) | (employees["HireDate"] > end_date)]
assert invalid_hire_range.empty, f"Empleados con HireDate fuera del rango 2015-01-01 → 2025-08-31:\n{invalid_hire_range}"


# IDs únicos y consecutivos (opcional, según generadores)
for df, col, name in [
    (categories, "CategoryID", "Categories"),
    (products, "ProductID", "Products"),
    (customers, "CustomerID", "Customers"),
    (employees, "EmployeeID", "Employees"),
    (stores, "StoreID", "Stores"),
    (sales, "SaleID", "Sales")
]:
    duplicates = df[df.duplicated(col, keep=False)]
    assert duplicates.empty, f"IDs duplicados en {name} ({col}):\n{duplicates}"


# Cantidades de productos coherentes
invalid_quantity = products[products["QuantityPerUnit"] <= 0]
assert invalid_quantity.empty, f"Productos con QuantityPerUnit <= 0:\n{invalid_quantity}"


# Comprueba que todos los campos de todas las tablas no estén vacíos ni sean nulos automáticamente
tables = {
    "Categories": categories,
    "Products": products,
    "Customers": customers,
    "Employees": employees,
    "Stores": stores,
    "Sales": sales
}

for name, df in tables.items():
    for col in df.columns:
        # Se revisa nulos
        invalid = df[df[col].isna() | (df[col].astype(str).str.strip() == "")]
        assert invalid.empty, f"Valores nulos o vacíos en {name}.{col}:\n{invalid}"


# Comprueba que los números de teléfono tengan 9 dígitos
for df, col, name in [(customers, "Phone", "Customers"), (employees, "Phone", "Employees")]:
    invalid_phones = df[~df[col].astype(str).str.fullmatch(r"\d{9}")]
    assert invalid_phones.empty, f"Números de teléfono inválidos en {name}:\n{invalid_phones}"


print("✅ Todos los tests de consistencia pasaron correctamente")