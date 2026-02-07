import os
from collections import defaultdict

# Ensure reports folder exists
REPORT_FOLDER = "reports"
REPORT_PATH = "reports/report.txt"

os.makedirs(REPORT_FOLDER, exist_ok=True)


# -------------------------------
# SUMMARY REPORT
# -------------------------------
def generate_summary(expenses):

    if not expenses:
        print("\nNo expense data available.")
        return

    total = sum(float(e.amount) for e in expenses)
    avg = total / len(expenses)

    print("\nSUMMARY REPORT")
    print("-" * 40)
    print(f"Total Expense : ₹{total:.2f}")
    print(f"Average Spend : ₹{avg:.2f}")


# -------------------------------
# CATEGORY-WISE SUMMARY
# -------------------------------
def category_report(expenses):   # ← RENAMED

    if not expenses:
        print("\nNo expense data available.")
        return

    data = defaultdict(float)

    for e in expenses:
        data[e.category] += float(e.amount)

    print("\nCATEGORY-WISE SUMMARY")
    print("-" * 40)

    for cat, amt in data.items():
        print(f"{cat:<15} : ₹{amt:.2f}")


# -------------------------------
# MONTHLY REPORT
# -------------------------------
def monthly_report(expenses):

    if not expenses:
        print("\nNo expense data available.")
        return

    monthly_data = defaultdict(float)

    for e in expenses:
        month = e.date[:7]   # YYYY-MM
        monthly_data[month] += float(e.amount)

    print("\nMONTHLY EXPENSE REPORT")
    print("-" * 40)

    for month, total in sorted(monthly_data.items()):
        print(f"{month} : ₹{total:.2f}")


# -------------------------------
# SAVE REPORT TO FILE
# -------------------------------
def save_report(expenses):

    if not expenses:
        print("\nNo data to save.")
        return

    total = sum(float(e.amount) for e in expenses)

    with open(REPORT_PATH, "w", encoding="utf-8") as file:

        file.write("Expense Report\n")
        file.write("====================\n")

        for e in expenses:
            file.write(str(e) + "\n")

        file.write("====================\n")
        file.write(f"Total Expense: ₹{total:.2f}")

    print("\nReport saved successfully.")
    print(f"Location: {REPORT_PATH}")
