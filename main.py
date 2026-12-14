
import pyodbc
import jdatetime


# ==========================================
# Database Class
# ==========================================

class Database:

    def __init__(self):

        self.connection = pyodbc.connect(
            "DRIVER={ODBC Driver 18 for SQL Server};"
            "SERVER=localhost;"
            "DATABASE=CarInsuranceDB;"
            "Trusted_Connection=yes;"
            "Encrypt=yes;"
            "TrustServerCertificate=yes;"
        )

        self.cursor = self.connection.cursor()

    def execute(self, query, params=()):

        self.cursor.execute(query, params)
        self.connection.commit()

    def fetch_all(self, query, params=()):

        self.cursor.execute(query, params)
        return self.cursor.fetchall()

    def close(self):

        self.cursor.close()
        self.connection.close()


# ==========================================
# Customer Class
# ==========================================

class Customer:

    def __init__(self, database):

        self.db = database

    def add_customer(self, full_name, phone, national_code):

        # Check national code format
        if not national_code.isdigit() or len(national_code) != 10:
            print("National code must contain exactly 10 digits!")
            return

        # Check duplicate national code
        query = """
        SELECT CustomerID
        FROM Customers
        WHERE NationalCode = ?
        """

        result = self.db.fetch_all(query, (national_code,))

        if result:
            print("This customer is already registered!")
            return

        # Insert new customer
        query = """
        INSERT INTO Customers
        (FullName, Phone, NationalCode)
        VALUES (?, ?, ?)
        """

        try:

            self.db.execute(
                query,
                (full_name, phone, national_code)
            )

            print("Customer added successfully!")

        except pyodbc.IntegrityError:

            print("This national code is already registered!")

    def show_customers(self):

        query = """
        SELECT CustomerID, FullName, Phone, NationalCode
        FROM Customers
        ORDER BY CustomerID
        """

        customers = self.db.fetch_all(query)

        print("\n--- Customers List ---")

        if not customers:
            print("No customers found.")
            return

        for customer in customers:

            print(
                f"ID: {customer[0]} | "
                f"Name: {customer[1]} | "
                f"Phone: {customer[2]} | "
                f"National Code: {customer[3]}"
            )


# ==========================================
# Insurance Class
# ==========================================

class Insurance:

    def __init__(self, database):

        self.db = database

    def show_insurances(self):

        query = """
        SELECT InsuranceID, InsuranceName, BasePrice
        FROM Insurances
        ORDER BY InsuranceID
        """

        insurances = self.db.fetch_all(query)

        print("\n--- Available Insurances ---")

        if not insurances:
            print("No insurance types found.")
            return

        for insurance in insurances:

            print(
                f"ID: {insurance[0]} | "
                f"Name: {insurance[1]} | "
                f"Price: {insurance[2]:,.0f}"
            )


# ==========================================
# Insurance System Class
# ==========================================

class InsuranceSystem:

    def __init__(self):

        self.db = Database()

        self.customer = Customer(self.db)

        self.insurance = Insurance(self.db)

    # --------------------------------------
    # Issue Insurance
    # --------------------------------------

    def issue_insurance(self):

        print("\n--- Issue Insurance ---")

        # Show customers
        self.customer.show_customers()

        customer_id = int(input("\nEnter Customer ID: "))

        # Show insurance types
        self.insurance.show_insurances()

        insurance_id = int(input("\nEnter Insurance ID: "))

        # Get insurance price from database
        query = """
        SELECT BasePrice
        FROM Insurances
        WHERE InsuranceID = ?
        """

        result = self.db.fetch_all(
            query, (insurance_id,)
        )

        if not result:
            print("Insurance not found!")
            return

        price = result[0][0]

        # Get Jalali start date
        start_input = input(
            "\nEnter Start Date (YYYY-MM-DD): "
        )

        try:

            year, month, day = map(
                int, start_input.split("-")
            )

            start_jalali = jdatetime.date(
                year, month, day
            )

            # Calculate one year later
            end_day = day

            while end_day > 0:

                try:

                    end_jalali = jdatetime.date(
                        year + 1,
                        month,
                        end_day
                    )

                    break

                except ValueError:

                    end_day -= 1

            if end_day == 0:
                print("Could not calculate end date!")
                return

            # Convert dates to Gregorian
            start_date = start_jalali.togregorian()

            end_date = end_jalali.togregorian()

        except (ValueError, TypeError):

            print("Invalid date! Use YYYY-MM-DD format.")
            return

        # Call stored procedure
        query = """
        EXEC dbo.AddCustomerInsurance ?, ?, ?, ?, ?
        """

        try:

            self.db.execute(
                query,
                (
                    customer_id,
                    insurance_id,
                    start_date,
                    end_date,
                    price
                )
            )

            print("\nInsurance issued successfully!")

            print("Insurance Price:", f"{price:,.0f}")

            print("Start Date:", start_jalali)

            print("End Date:", end_jalali)

        except pyodbc.Error as error:

            print("\nDatabase Error:", error)

    # --------------------------------------
    # Show Customer Insurances
    # --------------------------------------

    def show_customer_insurances(self):

        customer_id = int(
            input("\nEnter Customer ID: ")
        )

        query = """
        SELECT
            C.FullName,
            I.InsuranceName,
            CI.StartDate,
            CI.EndDate,
            CI.Price,

            CASE
                WHEN CI.StartDate <= CAST(GETDATE() AS DATE)
                AND CI.EndDate >= CAST(GETDATE() AS DATE)
                THEN 'Active'
                ELSE 'Expired'
            END

        FROM CustomerInsurances CI

        INNER JOIN Customers C
        ON CI.CustomerID = C.CustomerID

        INNER JOIN Insurances I
        ON CI.InsuranceID = I.InsuranceID

        WHERE C.CustomerID = ?
        """

        results = self.db.fetch_all(
            query, (customer_id,)
        )

        print("\n--- Customer Insurance List ---")

        if not results:
            print("No insurance records found.")
            return

        for row in results:

            start_jalali = jdatetime.date.fromgregorian(
                date=row[2]
            )

            end_jalali = jdatetime.date.fromgregorian(
                date=row[3]
            )

            print(
                f"\nCustomer: {row[0]}\n"
                f"Insurance: {row[1]}\n"
                f"Start Date: {start_jalali}\n"
                f"End Date: {end_jalali}\n"
                f"Price: {row[4]:,.0f}\n"
                f"Status: {row[5]}"
            )

    # --------------------------------------
    # Active Insurance Count
    # --------------------------------------

    def show_active_insurance_count(self):

        customer_id = int(
            input("\nEnter Customer ID: ")
        )

        query = """
        SELECT dbo.GetActiveInsuranceCount(?)
        """

        result = self.db.fetch_all(
            query, (customer_id,)
        )

        print(
            "\nActive Insurance Count:",
            result[0][0]
        )

    # --------------------------------------
    # Main Menu
    # --------------------------------------

    def menu(self):

        while True:

            print("\n==============================")
            print(" CAR INSURANCE MANAGEMENT")
            print("==============================")

            print("1. Add Customer")
            print("2. Show Customers")
            print("3. Show Insurance Types")
            print("4. Issue Insurance")
            print("5. Show Customer Insurances")
            print("6. Show Active Insurance Count")
            print("0. Exit")

            choice = input("\nEnter your choice: ")

            try:

                if choice == "1":

                    name = input("Enter Full Name: ")

                    phone = input("Enter Phone Number: ")

                    national_code = input(
                        "Enter National Code: "
                    )

                    self.customer.add_customer(
                        name,
                        phone,
                        national_code
                    )

                elif choice == "2":

                    self.customer.show_customers()

                elif choice == "3":

                    self.insurance.show_insurances()

                elif choice == "4":

                    self.issue_insurance()

                elif choice == "5":

                    self.show_customer_insurances()

                elif choice == "6":

                    self.show_active_insurance_count()

                elif choice == "0":

                    print("Program Closed.")

                    break

                else:

                    print("Invalid Choice!")

            except ValueError:

                print("Invalid input! Please enter valid values.")

            except pyodbc.Error as error:

                print("\nDatabase Error:", error)

            except Exception as error:

                print("\nUnexpected Error:", error)

        self.db.close()


# ==========================================
# Main Program
# ==========================================

if __name__ == "__main__":

    try:

        system = InsuranceSystem()

        system.menu()

    except pyodbc.Error as error:

        print("Database Connection Error:", error)
