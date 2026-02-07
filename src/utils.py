

from datetime import datetime


# -------------------------------
# Validate Amount
# -------------------------------
def validate_amount(amount_str):
    """
    Validate and convert amount input to float.
    """
    try:
        amount = float(amount_str)

        if amount <= 0:
            raise ValueError

        return amount

    except ValueError:
        print(" Invalid amount. Enter a positive number.")
        return None


# -------------------------------
# Validate Date
# -------------------------------
def validate_date(date_str):
    """
    Validate date format (YYYY-MM-DD).
    """
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return date_str

    except ValueError:
        print(" Invalid date format. Use YYYY-MM-DD.")
        return None


# -------------------------------
# Format Category
# -------------------------------
def format_category(category):
    """
    Standardize category text.
    Example: food -> Food
    """
    return category.strip().title()


# -------------------------------
# Format Description
# -------------------------------
def format_description(desc):
    """
    Clean description text.
    """
    return desc.strip().capitalize()


# -------------------------------
# Pause Screen
# -------------------------------
def pause():
    """
    Pause console until user presses Enter.
    """
    input("\nPress Enter to continue...")


# -------------------------------
# Print Divider
# -------------------------------
def print_divider():
    """
    Print UI divider line.
    """
    print("-" * 40)

