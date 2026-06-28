# ==========================
# expense.py
# Expense Management Module
# ==========================

from storage import load_data, save_data
from utils import validate_amount, validate_date


def add_expense():
    """
    Add a new expense.
    """

    expenses = load_data()

    print("\n====== Add Expense ======")

    while True:
        date = input("Enter Date (YYYY-MM-DD): ")

        if validate_date(date):
            break

        print("Invalid Date Format!")

    category = input("Enter Category: ").title()

    description = input("Enter Description: ")

    while True:
        amount = input("Enter Amount: ")

        amount = validate_amount(amount)

        if amount is not None:
            break

        print("Invalid Amount!")

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": amount
    }

    expenses.append(expense)

    save_data(expenses)

    print("\nExpense Added Successfully.")


def view_expenses():
    """
    Display all expenses.
    """

    expenses = load_data()

    if len(expenses) == 0:
        print("\nNo Expenses Found.")
        return

    print("\n============= ALL EXPENSES =============")

    for index, expense in enumerate(expenses, start=1):

        print(f"\nExpense #{index}")

        print(f"Date        : {expense['date']}")

        print(f"Category    : {expense['category']}")

        print(f"Description : {expense['description']}")

        print(f"Amount      : ₹{expense['amount']:.2f}")


def delete_expense():
    """
    Delete an expense.
    """

    expenses = load_data()

    if len(expenses) == 0:
        print("\nNo Expenses Found.")
        return

    view_expenses()

    try:

        number = int(input("\nEnter Expense Number to Delete: "))

        if number < 1 or number > len(expenses):

            print("Invalid Expense Number.")

            return

        deleted = expenses.pop(number - 1)

        save_data(expenses)

        print("\nExpense Deleted Successfully.")

        print(f"Deleted : {deleted['description']}")

    except ValueError:

        print("Invalid Input.")
        # ==========================
# expense.py
# Expense Management Module
# ==========================

from storage import load_data, save_data
from utils import validate_amount, validate_date


def add_expense():
    """
    Add a new expense.
    """

    expenses = load_data()

    print("\n====== Add Expense ======")

    while True:
        date = input("Enter Date (YYYY-MM-DD): ")

        if validate_date(date):
            break

        print("Invalid Date Format!")

    category = input("Enter Category: ").title()

    description = input("Enter Description: ")

    while True:
        amount = input("Enter Amount: ")

        amount = validate_amount(amount)

        if amount is not None:
            break

        print("Invalid Amount!")

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": amount
    }

    expenses.append(expense)

    save_data(expenses)

    print("\nExpense Added Successfully.")


def view_expenses():
    """
    Display all expenses.
    """

    expenses = load_data()

    if len(expenses) == 0:
        print("\nNo Expenses Found.")
        return

    print("\n============= ALL EXPENSES =============")

    for index, expense in enumerate(expenses, start=1):

        print(f"\nExpense #{index}")

        print(f"Date        : {expense['date']}")

        print(f"Category    : {expense['category']}")

        print(f"Description : {expense['description']}")

        print(f"Amount      : ₹{expense['amount']:.2f}")


def delete_expense():
    """
    Delete an expense.
    """

    expenses = load_data()

    if len(expenses) == 0:
        print("\nNo Expenses Found.")
        return

    view_expenses()

    try:

        number = int(input("\nEnter Expense Number to Delete: "))

        if number < 1 or number > len(expenses):

            print("Invalid Expense Number.")

            return

        deleted = expenses.pop(number - 1)

        save_data(expenses)

        print("\nExpense Deleted Successfully.")

        print(f"Deleted : {deleted['description']}")

    except ValueError:

        print("Invalid Input.")
        
     