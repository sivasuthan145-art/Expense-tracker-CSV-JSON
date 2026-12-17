import json
import csv
import os
from datetime import datetime

# File names
JSON_FILE = "expenses.json"
CSV_FILE = "expenses.csv"


# Load expenses from JSON
def load_expenses():
    if not os.path.exists(JSON_FILE):
        return []

    try:
        with open(JSON_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

            if isinstance(data, list):
                return data

            return []

    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read expense data.")
        return []


# Save expenses to JSON and CSV
def save_expenses(expenses):

    with open(JSON_FILE, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)

    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["title", "amount", "category", "date"]
        )

        writer.writeheader()
        writer.writerows(expenses)


# Add a new expense
def add_expense(expenses):

    print("\n===== ADD EXPENSE =====")

    title = input("Enter expense name: ").strip()

    if not title:
        print("Expense name cannot be empty!")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    expense = {
        "title": title,
        "amount": amount,
        "category": category,
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("\nExpense added successfully!")


# View all expenses
def view_expenses(expenses):

    if not expenses:
        print("\nNo expenses available.")
        return

    print("\n===== EXPENSE HISTORY =====")

    total = 0

    for index, expense in enumerate(expenses, start=1):

        print(
            f"{index}. {expense['title']} | "
            f"Rs.{expense['amount']:.2f} | "
            f"{expense['category']} | "
            f"{expense.get('date', 'Old Record')}"
        )

        total += expense["amount"]

    print("----------------------------")
    print(f"Total Expenses: Rs.{total:.2f}")


# Category-wise expense summary
def category_summary(expenses):

    if not expenses:
        print("\nNo expenses to summarize.")
        return

    categories = {}

    for expense in expenses:

        category = expense["category"]
        amount = expense["amount"]

        categories[category] = (
            categories.get(category, 0) + amount
        )

    print("\n===== CATEGORY SUMMARY =====")

    for category, total in categories.items():

        print(f"{category:<15}: Rs.{total:.2f}")

    grand_total = sum(categories.values())

    print("----------------------------")
    print(f"Total           : Rs.{grand_total:.2f}")


# Delete an expense
def delete_expense(expenses):

    if not expenses:
        print("\nNo expenses available.")
        return

    print("\n===== DELETE EXPENSE =====")

    for index, expense in enumerate(expenses, start=1):

        print(
            f"{index}. {expense['title']} | "
            f"Rs.{expense['amount']:.2f} | "
            f"{expense['category']}"
        )

    try:
        choice = int(input("\nEnter expense number to delete: "))

        if 1 <= choice <= len(expenses):

            removed = expenses.pop(choice - 1)

            save_expenses(expenses)

            print(
                f"\n{removed['title']} deleted successfully!"
            )

        else:
            print("Invalid expense number!")

    except ValueError:
        print("Please enter a valid number!")


# Monthly expense report
def monthly_report(expenses):

    if not expenses:
        print("\nNo expenses available.")
        return

    month = input(
        "\nEnter month (YYYY-MM): "
    ).strip()

    try:
        datetime.strptime(month, "%Y-%m")

    except ValueError:
        print("Invalid month format! Use YYYY-MM.")
        return

    monthly_expenses = [
        item for item in expenses
        if item.get("date", "").startswith(month)
    ]

    if not monthly_expenses:
        print("\nNo expenses found for this month.")
        return

    total = 0

    print("\n===== MONTHLY EXPENSE REPORT =====")
    print("Month:", month)

    for item in monthly_expenses:

        print(
            f"{item['title']} | "
            f"Rs.{item['amount']:.2f} | "
            f"{item['category']}"
        )

        total += item["amount"]

    print("-------------------------------")
    print(f"Monthly Total: Rs.{total:.2f}")


# Main application
def main():

    expenses = load_expenses()

    while True:

        print("\n===== EXPENSE TRACKER =====")

        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Category Summary")
        print("4. Delete Expense")
        print("5. Monthly Report")
        print("6. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            category_summary(expenses)

        elif choice == "4":
            delete_expense(expenses)

        elif choice == "5":
            monthly_report(expenses)

        elif choice == "6":
            print("\nThank you for using Expense Tracker!")
            break

        else:
            print("\nInvalid choice. Try again!")


# Program execution
if __name__ == "__main__":
    main()