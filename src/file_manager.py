import csv
from src.expense import Expense

FILE_PATH = "data/expenses.csv"


def save_expense(expense):
    with open(FILE_PATH, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            expense.amount,
            expense.category,
            expense.date,
            expense.description
        ])


def load_expenses():
    expenses = []

    try:
        with open(FILE_PATH, "r") as file:
            reader = csv.reader(file)
            next(reader)

            for row in reader:
                expenses.append(Expense(*row))

    except FileNotFoundError:
        pass

    return expenses


# SEARCH EXPENSES

def search_expenses(keyword):

    expenses = load_expenses()

    results = []

    keyword = keyword.lower()

    for e in expenses:

        if (
            keyword in e.category.lower()
            or keyword in e.description.lower()
            or keyword in e.date
        ):
            results.append(e)

    return results
