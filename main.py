import sqlite3
from datetime import datetime

conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type TEXT,
    category TEXT,
    amount REAL,
    date TEXT
)
""")
conn.commit()


def add_transaction():
    transaction_type = input("Income or Expense: ").strip().title()
    if transaction_type not in ["Income", "Expense"]:
        print("Invalid transaction type!")
        return

    category = input("Enter category: ").strip()
    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be positive!")
            return
    except ValueError:
        print("Enter a valid amount!")
        return

    date = datetime.now().strftime("%Y-%m-%d")

    cursor.execute(
        "INSERT INTO transactions (type, category, amount, date) VALUES (?, ?, ?, ?)",
        (transaction_type, category, amount, date)
    )
    conn.commit()
    print("Transaction added successfully!")


def view_transactions():
    cursor.execute("SELECT * FROM transactions")
    records = cursor.fetchall()

    if not records:
        print("No transactions found.")
        return

    for record in records:
        print(record)


def show_summary():
    cursor.execute("""
        SELECT type, SUM(amount)
        FROM transactions
        GROUP BY type
    """)
    records = cursor.fetchall()

    print("\n--- Financial Summary ---")
    for transaction_type, total in records:
        print(f"{transaction_type}: ₹{total:.2f}")


while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Transaction")
    print("2. View Transactions")
    print("3. View Summary")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_transaction()
    elif choice == "2":
        view_transactions()
    elif choice == "3":
        show_summary()
    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice!")

conn.close()
