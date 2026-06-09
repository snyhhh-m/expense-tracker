import mysql.connector

# connection
conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="sneha282007",
    database="expense_tracker",
    port=3307
)

cursor = conn.cursor()


def add_expense():
    title = input("Enter title: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")

    query = "INSERT INTO expenses (title, amount, category) VALUES (%s, %s, %s)"
    values = (title, amount, category)

    cursor.execute(query, values)
    conn.commit()

    print("Expense added successfully ✅")


def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    print("\nID | Title | Amount | Category | Date")
    print("-" * 50)

    for row in rows:
     print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4].strftime('%Y-%m-%d %H:%M:%S')}")


def delete_expense():
    exp_id = int(input("Enter expense ID to delete: "))

    cursor.execute("DELETE FROM expenses WHERE id = %s", (exp_id,))
    conn.commit()

    print("Expense deleted successfully 🗑️")


def total_expense():
    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]

    print("Total Expense =", total)


while True:
    print("\n===== EXPENSE TRACKER MENU =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Total Expense")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        delete_expense()
    elif choice == "4":
        total_expense()
    elif choice == "5":
        print("Exiting... 👋")
        break
    else:
        print("Invalid choice ❌") 