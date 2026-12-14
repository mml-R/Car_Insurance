# Car Insurance Management System

A console-based Car Insurance Management System developed using Python, Object-Oriented Programming (OOP), and Microsoft SQL Server.

## Project Overview

The Car Insurance Management System is designed to manage customer information and vehicle insurance policies.

The application allows users to register customers, view available insurance types, issue insurance policies, view customer insurance records, and check the number of active insurance policies through a simple console-based interface.

This project was developed as a university project for Database Laboratory and Software Engineering Laboratory courses.

## Features

- Register new customers.
- Prevent duplicate customer registration using National Code.
- Display all registered customers.
- Display available insurance types and their base prices.
- Issue insurance policies to customers.
- Automatically calculate insurance expiration dates.
- Support Jalali (Persian) dates.
- Store insurance information in Microsoft SQL Server.
- Display insurance policies belonging to a specific customer.
- Display insurance policy validity status (Active / Expired).
- Calculate the number of active insurance policies for each customer.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main Programming Language |
| Object-Oriented Programming (OOP) | Application Structure |
| Microsoft SQL Server | Database Management |
| pyodbc | Python–SQL Server Connectivity |
| jdatetime | Jalali Date Handling |
| SQL | Database Queries and Operations |

## Project Structure

```text
CarInsurance/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── Database/
│   ├── script.sql
│
├── Diagrams/
│   ├── Class Diagram.png
│   ├── Usecase Diagram.png
│   ├── State Diagram.png
│   └── ...
│
└── Documents/
    ├──Inception/
    ├──Elaboration/

```

## Database Design

The application uses a relational database consisting of three main tables.

### 1. Customers

Stores customer information.

| Column | Description |
|---|---|
| CustomerID | Primary Key |
| FullName | Customer's full name |
| Phone | Customer's phone number |
| NationalCode | Customer's unique national identification code |

### 2. Insurances

Stores available insurance types and their base prices.

| Column | Description |
|---|---|
| InsuranceID | Primary Key |
| InsuranceName | Insurance type name |
| BasePrice | Base price of the insurance |

### 3. CustomerInsurances

Stores insurance policies issued to customers.

| Column | Description |
|---|---|
| CustomerInsuranceID | Primary Key |
| CustomerID | Foreign Key referencing Customers |
| InsuranceID | Foreign Key referencing Insurances |
| StartDate | Insurance start date |
| EndDate | Insurance expiration date |
| Price | Final insurance price |

### Database Relationships

- One customer can have multiple insurance policies.
- One insurance type can be associated with multiple customer policies.
- The CustomerInsurances table acts as a junction table between Customers and Insurances.
- The relationship between Customers and Insurances is many-to-many.

## Stored Procedure and Database Function

The database includes one Stored Procedure and one user-defined Function.

### Stored Procedure: `AddCustomerInsurance`

Inserts a new insurance policy into the CustomerInsurances table.

### Function: `GetActiveInsuranceCount`

Returns the number of currently active insurance policies belonging to a specified customer.

## Installation and Setup

### Prerequisites

Make sure the following software and components are installed:

- Python 3.x
- Microsoft SQL Server
- SQL Server Management Studio (SSMS)
- Microsoft ODBC Driver 18 for SQL Server

### 1. Clone the Repository

```bash
git clone <repository-url>
cd CarInsurance
```

### 2. Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

### 3. Create the Database

Open SQL Server Management Studio and execute the SQL scripts located in the `Database` directory.

Execute the scripts in the following order:

1. Create the database.
2. Create the database tables and relationships.
3. Insert the initial insurance types.
4. Create the stored procedure.
5. Create the database function.

### 4. Configure the Database Connection

Open `main.py` and locate the database connection settings inside the `Database` class.

Update the SQL Server instance name if necessary.

Example connection configuration:

```python
"SERVER=localhost;"
"DATABASE=CarInsuranceDB;"
"Trusted_Connection=yes;"
"Encrypt=yes;"
"TrustServerCertificate=yes;"
```

Make sure the server instance, database name, and ODBC Driver match your local configuration.

### 5. Run the Application

Run the following command from the project directory:

```bash
python main.py
```

## Main Menu

After launching the application, the following menu is displayed:

```text
==============================
 CAR INSURANCE MANAGEMENT
==============================

1. Add Customer
2. Show Customers
3. Show Insurance Types
4. Issue Insurance
5. Show Customer Insurances
6. Show Active Insurance Count
0. Exit
```

## Application Architecture

The Python application consists of four main classes:

### Database

Responsible for establishing the database connection and executing SQL commands.

### Customer

Handles customer registration and displaying customer information.

### Insurance

Retrieves and displays available insurance types.

### InsuranceSystem

Manages the main application workflow, including insurance issuance, displaying customer policies, and checking active insurance counts.

## Project Scope and Limitations

This version is a basic console-based application developed for educational purposes.

The following features are not included in the current version:

- Graphical User Interface (GUI)
- Online payment processing
- Insurance claim management
- User authentication and role management
- Automatic policy renewal
- Online customer portal
- Vehicle information management

## Project Documentation

The `Documentation` directory contains the project's software engineering documents, including:

- Vision Document
- Glossary
- Use Case Document
- Software Requirements Specification (SRS)
- Class Reports

The `Diagrams` directory contains UML diagrams created using Sparx Enterprise Architect.

## Author

Developed as a university project for Database Laboratory and Software Engineering Laboratory courses.

## License

This project is intended for educational and academic purposes.
