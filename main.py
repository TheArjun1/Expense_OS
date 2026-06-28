from expense import add_expense, view_expenses
from reports import total_expense

while True:
    print("\n===== ExpenseOS =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expense()

    elif choice == "4":
        print("Thank you for using ExpenseOS ❤️")
        break

    else:
        print("Invalid Choice!")