from src.expense import Expense

def test_expense():
    e = Expense(100, "Food", "2026-01-01", "Lunch")
    assert e.amount == 100
