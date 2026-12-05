# Personal Budget Tracker
# Author: Vanessa Bushman
# User interface and spending analysis
# AI assistance used to debug the menu function.

import db
import statistics
from models import Expense


def display_menu():
    print("PERSONAL BUDGET TRACKER")
    print()
    print("1 - View expenses")
    print("2 - Add expense")
    print("3 - Update expense")
    print("4 - Delete expense")
    print("5 - View spending by category")
    print("6 - View spending statistics")
    print("7 - Exit")


def view_expenses():
    expenses = db.get_expenses()

    if not expenses:
        print("No expenses found.")
        return

    for expense in expenses:
        print(expense)

def add_expense():
    name = input("Expense name: ")
    # AI assistance used for input validation.
    try:
        amount = float(input("Amount: "))
        if amount < 0:
            print("Amount cannot be negative.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return
    date = input("Date (YYYY-MM-DD): ")
    category = input("Category: ")
    payment_method = input("Payment method: ")
    expense = Expense(name, amount, date, category, payment_method)
    db.add_expense(expense)
    print("Expense added successfully.")

def update_expense():
    view_expenses()
    try:
        expense_id = int(input("Enter expense ID to update: "))
    except ValueError:
        print("Please enter a valid ID number.")
        return

    if expense_id not in [expense[0] for expense in db.get_expenses()]:
        print("Expense ID not found.")
        return

    name = input("Expense name: ")
    amount = float(input("Amount: "))
    date = input("Date (YYYY-MM-DD): ")
    category = input("Category: ")
    payment_method = input("Payment method: ")

    expense = Expense(name, amount, date, category, payment_method)
    db.update_expense(expense_id, expense)
    print("Expense updated successfully.")

def delete_expense():
    view_expenses()
    try:
        expense_id = int(input("Enter expense ID to delete: "))
    except ValueError:
        print("Please enter a valid ID number.")
        return

    if expense_id not in [expense[0] for expense in db.get_expenses()]:
        print("Expense ID not found.")
        return
    db.delete_expense(expense_id)
    print("Expense deleted successfully.")

def spending_by_category():
    expenses = db.get_expenses()

    if not expenses:
        print("No expenses found.")
        return

    totals = {}

    for expense in expenses:
        category = expense[4]
        amount = expense[2]
        totals[category] = totals.get(category, 0) + amount

    print("\nSPENDING BY CATEGORY")

    for category, total in totals.items():
        print(f"{category}: ${total:.2f}")
def spending_statistics():
    expenses = db.get_expenses()

    if not expenses:
        print("No expenses found.")
        return

    amounts = [expense[2] for expense in expenses]

    print("\nSPENDING STATISTICS")
    print(f"Number of expenses: {len(amounts)}")
    print(f"Total spending: ${sum(amounts):.2f}")
    print(f"Average expense: ${statistics.mean(amounts):.2f}")
    print(f"Median expense: ${statistics.median(amounts):.2f}")
    print(f"Largest expense: ${max(amounts):.2f}")
    print(f"Smallest expense: ${min(amounts):.2f}")
def main():
    db.create_table()

    while True:
        display_menu()
        command = input("Enter command: ")

        if command == "1":
            view_expenses()
        elif command == "2":
            add_expense()
        elif command == "3":
            update_expense()
        elif command == "4":
            delete_expense()
        elif command == "5":
            spending_by_category()
        elif command == "6":
            spending_statistics()            
        elif command == "7":
            print("Goodbye!")
            break
        else:
            print("Option selected:", command)


if __name__ == "__main__":
    main()
