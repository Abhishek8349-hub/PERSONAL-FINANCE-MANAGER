# -------------------------------
# IMPORTS
# -------------------------------

from src.expense import Expense
from src.file_manager import (
    save_expense,
    load_expenses,
    search_expenses
)

from src.report import (
    generate_summary,
    category_report,     # ← use this name
    monthly_report,
    save_report
)

from src.backup import create_backup
from src.utils import *


# -------------------------------
# ADD EXPENSE
# -------------------------------
def add_expense():

    print("\nADD NEW EXPENSE")
    print("-" * 40)

    # Amount
    amount = None
    while amount is None:
        amount = validate_amount(
            input("Enter amount: ")
        )

    # Date
    date = None
    while date is None:
        date = validate_date(
            input("Enter date (YYYY-MM-DD): ")
        )

    # Other inputs
    category = format_category(
        input("Enter category: ")
    )

    description = format_description(
        input("Enter description: ")
    )

    # Create object
    expense = Expense(
        amount,
        category,
        date,
        description
    )

    save_expense(expense)

    print("\nExpense added successfully.")
    pause()


# -------------------------------
# VIEW EXPENSES
# -------------------------------
def view_expenses():

    print("\nALL EXPENSES")
    print("-" * 40)

    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
    else:
        for e in expenses:
            print(e)

    pause()


# -------------------------------
# SEARCH EXPENSES
# -------------------------------
def search_menu():

    keyword = input("\nEnter search keyword: ")

    results = search_expenses(keyword)

    print("\nSEARCH RESULTS")
    print("-" * 40)

    if not results:
        print("No matching expenses found.")
    else:
        for e in results:
            print(e)

    pause()


# -------------------------------
# REPORTS MENU
# -------------------------------
def reports_menu():

    expenses = load_expenses()

    if not expenses:
        print("No data available.")
        pause()
        return

    while True:

        print("\nREPORTS MENU")
        print("1. Summary")
        print("2. Category-wise Summary")
        print("3. Monthly Report")
        print("4. Save Report")
        print("5. Back")

        choice = input("Choose: ")

        if choice == "1":
            generate_summary(expenses)

        elif choice == "2":
            category_report(expenses)

        elif choice == "3":
            monthly_report(expenses)

        elif choice == "4":
            save_report(expenses)

        elif choice == "5":
            break

        else:
            print("Invalid choice.")

        pause()


# -------------------------------
# MAIN MENU
# -------------------------------
def main_menu():

    while True:

        print("\nPERSONAL FINANCE MANAGER")
        print("-" * 40)
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Search Expenses")   # ← ADDED
        print("4. Reports")
        print("5. Backup Data")
        print("6. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            search_menu()      # ← ADDED

        elif choice == "4":
            reports_menu()

        elif choice == "5":
            create_backup()
            pause()

        elif choice == "6":
            print("Goodbye")
            break

        else:
            print("Invalid choice.")
