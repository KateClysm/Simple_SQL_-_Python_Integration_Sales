-- Esquema actualizado de la base de datos Sales

PRAGMA foreign_keys = ON;

-- Tabla: Categories
CREATE TABLE IF NOT EXISTS Categories (
    CategoryID INTEGER PRIMARY KEY AUTOINCREMENT,
    CategoryName VARCHAR(50) NOT NULL UNIQUE
);

-- Tabla: Products
CREATE TABLE IF NOT EXISTS Products (
    ProductID INTEGER PRIMARY KEY AUTOINCREMENT,
    Name VARCHAR(50) NOT NULL,
    QuantityPerUnit INT,
    Price DECIMAL(10,2),
    CategoryID INTEGER,
    FOREIGN KEY (CategoryID) REFERENCES Categories(CategoryID)
);

-- Tabla: Customers
CREATE TABLE IF NOT EXISTS Customers (
    CustomerID INTEGER PRIMARY KEY AUTOINCREMENT,
    FirstName VARCHAR(50) NOT NULL,
    LastName VARCHAR(50) NOT NULL,
    Email VARCHAR(100) UNIQUE,
    Phone VARCHAR(20),
    City VARCHAR(50)
);

-- Tabla: Employees
CREATE TABLE IF NOT EXISTS Employees (
    EmployeeID INTEGER PRIMARY KEY AUTOINCREMENT,
    FirstName VARCHAR(50) NOT NULL,
    LastName VARCHAR(50) NOT NULL,
    Position VARCHAR(50),
    HireDate DATE,
    Email VARCHAR(100) UNIQUE,
    Phone VARCHAR(20)
);

-- Tabla: Stores
CREATE TABLE IF NOT EXISTS Stores (
    StoreID INTEGER PRIMARY KEY AUTOINCREMENT,
    StoreName VARCHAR(100) NOT NULL,
    City VARCHAR(50)
);

-- Tabla: Sales
CREATE TABLE IF NOT EXISTS Sales (
    SaleID INTEGER PRIMARY KEY AUTOINCREMENT,
    SaleDate DATE NOT NULL,
    QuantitySold INT NOT NULL,
    TotalAmount DECIMAL(10,2) NOT NULL,
    ProductID INTEGER NOT NULL,
    CustomerID INTEGER NOT NULL,
    EmployeeID INTEGER NOT NULL,
    StoreID INTEGER NOT NULL,
    FOREIGN KEY (ProductID) REFERENCES Products(ProductID),
    FOREIGN KEY (CustomerID) REFERENCES Customers(CustomerID),
    FOREIGN KEY (EmployeeID) REFERENCES Employees(EmployeeID),
    FOREIGN KEY (StoreID) REFERENCES Stores(StoreID)
);
