PRAGMA foreign_keys = ON;

-- Table: Categories
CREATE TABLE IF NOT EXISTS Categories (
    CategoryID INTEGER PRIMARY KEY AUTOINCREMENT,
    CategoryName VARCHAR(50) NOT NULL UNIQUE
);

-- Table: Cities
CREATE TABLE IF NOT EXISTS Cities (
    CityID INTEGER PRIMARY KEY AUTOINCREMENT,
    CityName VARCHAR(100) NOT NULL UNIQUE
);

-- Table: PaymentMethods
CREATE TABLE IF NOT EXISTS PaymentMethods (
    PaymentMethodID INTEGER PRIMARY KEY AUTOINCREMENT,
    MethodName VARCHAR(50) NOT NULL
);

-- Table: Customers
CREATE TABLE IF NOT EXISTS Customers (
    CustomerID INTEGER PRIMARY KEY AUTOINCREMENT,
    FirstName VARCHAR(50) NOT NULL,
    LastName VARCHAR(50) NOT NULL,
    Email VARCHAR(100) UNIQUE,
    Phone VARCHAR(20)
);

-- Table: EmployeeTypes
CREATE TABLE IF NOT EXISTS EmployeeTypes (
    EmployeeTypeID INTEGER PRIMARY KEY AUTOINCREMENT,
    Position VARCHAR(50) NOT NULL
);

-- Table: Employees
CREATE TABLE IF NOT EXISTS Employees (
    EmployeeID INTEGER PRIMARY KEY AUTOINCREMENT,
    FirstName VARCHAR(50) NOT NULL,
    LastName VARCHAR(50) NOT NULL,
    HireDate DATE NOT NULL,
    Email VARCHAR(100) NOT NULL UNIQUE,
    Phone VARCHAR(20) NOT NULL,
    ReportsTo INTEGER,
    EmployeeTypeID INTEGER NOT NULL,
    FOREIGN KEY (ReportsTo) REFERENCES Employees(EmployeeID),
    FOREIGN KEY (EmployeeTypeID) REFERENCES EmployeeTypes(EmployeeTypeID)
);

-- Table: EmployeesStores
CREATE TABLE IF NOT EXISTS EmployeesStores (
    EmployeeID INTEGER NOT NULL,
    StoreID INTEGER NOT NULL,
    PRIMARY KEY (EmployeeID, StoreID),
    FOREIGN KEY (EmployeeID) REFERENCES Employees(EmployeeID),
    FOREIGN KEY (StoreID) REFERENCES Stores(StoreID)
);

-- Table: Stores
CREATE TABLE IF NOT EXISTS Stores (
    StoreID INTEGER PRIMARY KEY AUTOINCREMENT,
    StoreName VARCHAR(100) NOT NULL,
    CityID INTEGER NOT NULL,
    FOREIGN KEY (CityID) REFERENCES Cities(CityID)
);

-- Table: SalesPersons
CREATE TABLE IF NOT EXISTS SalesPersons (
    EmployeeID INTEGER PRIMARY KEY,
    FOREIGN KEY (EmployeeID) REFERENCES Employees(EmployeeID)
);

-- Table: Sales
CREATE TABLE IF NOT EXISTS Sales (
    SaleID INTEGER PRIMARY KEY AUTOINCREMENT,
    SaleDate DATE NOT NULL,
    CustomerID INTEGER NOT NULL,
    EmployeeID INTEGER NOT NULL,
    StoreID INTEGER NOT NULL,
    PaymentMethodID INTEGER NOT NULL,
    FOREIGN KEY (CustomerID) REFERENCES Customers(CustomerID),
    FOREIGN KEY (EmployeeID) REFERENCES SalesPersons(EmployeeID),
    FOREIGN KEY (StoreID) REFERENCES Stores(StoreID),
    FOREIGN KEY (PaymentMethodID) REFERENCES PaymentMethods(PaymentMethodID)
);

-- Table: SalesProducts
CREATE TABLE IF NOT EXISTS SalesProducts (
    SaleID INTEGER NOT NULL,
    ProductID INTEGER NOT NULL,
    QuantitySold INT NOT NULL,
    Price DECIMAL(10,2) NOT NULL,
    Discount INT,
    TotalAmount DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (SaleID) REFERENCES Sales(SaleID),
    FOREIGN KEY (ProductID) REFERENCES Products(ProductID)
);

-- Table: Products
CREATE TABLE IF NOT EXISTS Products (
    ProductID INTEGER PRIMARY KEY AUTOINCREMENT,
    Name VARCHAR(50) NOT NULL,
    QuantityPerUnit INT NOT NULL,
    Price DECIMAL(10,2) NOT NULL,
    UnitsInStock INT NOT NULL,
    UnitsInOrder INT NOT NULL,
    CategoryID INTEGER NOT NULL,
    FOREIGN KEY (CategoryID) REFERENCES Categories(CategoryID)
);