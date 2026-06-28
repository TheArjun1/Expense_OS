
from storage import load_data


def total_expense():
    """
    Display total amount spent.
    """

    expenses = load_data()

    if len(expenses) == 0:
        print("\nNo expenses found.")
        return

    total = 0

    for expense in expenses:
        total += expense["amount"]

    print("\n========== TOTAL EXPENSE ==========")
    print(f"Total Spending : ₹{total:.2f}")


def category_report():
    """
    Display category-wise spending.
    """

    expenses = load_data()

    if len(expenses) == 0:
        print("\nNo expenses found.")
        return

    category_total = {}

    for expense in expenses:

        category = expense["category"]
        amount = expense["amount"]

        if category in category_total:
            category_total[category] += amount
        else:
            category_total[category] = amount

    print("\n====== CATEGORY REPORT ======")

    for category, total in category_total.items():
        print(f"{category:<15} : ₹{total:.2f}")


def highest_expense():
    """
    Display highest expense.
    """

    expenses = load_data()

    if len(expenses) == 0:
        print("\nNo expenses found.")
        return

    highest = max(expenses, key=lambda expense: expense["amount"])

    print("\n====== HIGHEST EXPENSE ======")
    print(f"Date        : {highest['date']}")
    print(f"Category    : {highest['category']}")
    print(f"Description : {highest['description']}")
    print(f"Amount      : ₹{highest['amount']:.2f}")


def lowest_expense():
    """
    Display lowest expense.
    """

    expenses = load_data()

    if len(expenses) == 0:
        print("\nNo expenses found.")
        return

    lowest = min(expenses, key=lambda expense: expense["amount"])

    print("\n====== LOWEST EXPENSE ======")
    print(f"Date        : {lowest['date']}")
    print(f"Category    : {lowest['category']}")
    print(f"Description : {lowest['description']}")
    print(f"Amount      : ₹{lowest['amount']:.2f}")


def average_expense():
    """
    Display average expense.
    """

    expenses = load_data()

    if len(expenses) == 0:
        print("\nNo expenses found.")
        return

    total = 0

    for expense in expenses:
        total += expense["amount"]

    average = total / len(expenses)

    print("\n====== AVERAGE EXPENSE ======")
    print(f"Average Spending : ₹{average:.2f}")