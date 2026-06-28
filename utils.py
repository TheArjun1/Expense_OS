

import os
from datetime import datetime


def clear_screen():
    """
    Clear terminal screen.
    """

    os.system("cls" if os.name == "nt" else "clear")


def print_header(title):
    """
    Print a formatted heading.
    """

    print("\n" + "=" * 45)
    print(title.center(45))
    print("=" * 45)


def pause():
    """
    Pause the program until user presses Enter.
    """

    input("\nPress Enter to continue...")


def validate_amount(amount):
    """
    Validate expense amount.
    """

    try:
        amount = float(amount)

        if amount <= 0:
            return None

        return amount

    except ValueError:
        return None


def validate_date(date):
    """
    Validate date in YYYY-MM-DD format.
    """

    try:
        datetime.strptime(date, "%Y-%m-%d")
        return True

    except ValueError:
        return False


def format_currency(amount):
    """
    Format amount as Indian Rupees.
    """

    return f"₹{amount:.2f}"