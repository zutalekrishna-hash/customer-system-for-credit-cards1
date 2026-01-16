import sqlite3

# ---------- Database Setup ----------
conn = sqlite3.connect("credit_system.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    income INTEGER,
    credit_score INTEGER,
    existing_loan TEXT
)
""")
conn.commit()


# ---------- Eligibility Check ----------
def check_eligibility(age, income, credit_score, existing_loan):
    if age < 21:
        return "Rejected: Age below 21"
    if income < 15000:
        return "Rejected: Income too low"
    if credit_score < 650:
        return "Rejected: Low credit score"
    if existing_loan.lower() == "yes":
        return "Rejected: Existing loan active"
    return "Approved"


# ---------- CRUD Operations ----------

def add_customer():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    income = int(input("Enter Monthly Income: "))
    credit_score = int(input("Enter Credit Score: "))
    existing_loan = input("Existing Loan (Yes/No): ")

    cursor.execute("""
    INSERT INTO customers (name, age, income, credit_score, existing_loan)
    VALUES (?, ?, ?, ?, ?)
    """, (name, age, income, credit_score, existing_loan))

    conn.commit()
    print("Customer added successfully!")


def view_customers():
    cursor.execute("SELECT * FROM customers")
    records = cursor.fetchall()

    print("\n--- Customer Records ---")
    for row in records:
        print(row)


def update_customer():
    cust_id = int(input("Enter Customer ID to Update: "))
    income = int(input("Enter New Income: "))
    credit_score = int(input("Enter New Credit Score: "))

    cursor.execute("""
    UPDATE customers
    SET income = ?, credit_score = ?
    WHERE id = ?
    """, (income, credit_score, cust_id))

    conn.commit()
    print("Customer updated successfully!")


def delete_customer():
    cust_id = int(input("Enter Customer ID to Delete: "))

    cursor.execute("DELETE FROM customers WHERE id = ?", (cust_id,))
    conn.commit()
    print("Customer deleted successfully!")


def check_customer_eligibility():
    cust_id = int(input("Enter Customer ID for Eligibility Check: "))

    cursor.execute("SELECT age, income, credit_score, existing_loan FROM customers WHERE id = ?", (cust_id,))
    data = cursor.fetchone()

    if data:
        result = check_eligibility(*data)
        print("Eligibility Result:", result)
    else:
        print("Customer not found!")


# ---------- Main Menu ----------
def main():
    while True:
        print("\n====== Customer Credit Eligibility System ======")
        print("1. Add Customer")
        print("2. View Customers")
        print("3. Update Customer")
        print("4. Delete Customer")
        print("5. Check Eligibility")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_customer()
        elif choice == '2':
            view_customers()
        elif choice == '3':
            update_customer()
        elif choice == '4':
            delete_customer()
        elif choice == '5':
            check_customer_eligibility()
        elif choice == '6':
            print("Exiting system...")
            break
        else:
            print("Invalid choice! Try again.")

    conn.close()


# ---------- Run Program ----------
if __name__ == "__main__":
    main()