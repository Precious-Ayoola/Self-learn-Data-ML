import csv
from expense_manager import add_expense, list_expenses, delete_expense
from income_manager import add_income, list_income
from utils import format_currency, calculate_total, get_month_key
from budget_manager import set_monthly_budget, get_monthly_budget
from datetime import datetime


def show_menu():
    print("\n=== Smart Expense Tracker ===")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. View Expenses by Category")
    print("5. Add Income")
    print("6. View Income")
    print("7. Show Balance")
    print("8. Show Monthly Expense Summary")
    print("9. Show Monthly Income Summary")
    print("10. Export Expenses to CSV")
    print("11. Export Income to CSV")
    print("12. Set Monthly Budget")
    print("13. Check Budget Status")
    print("14. Exit")


def display_expenses(expenses):
    if not expenses:
        print("\nNo expenses found.")
        return

    print("\n--- Your Expenses ---")
    for idx, e in enumerate(expenses, start=1):
        amount_str = format_currency(e["amount"])
        category = e.get("category", "uncategorized")
        print(
            f"{idx}. {e['title']} ({category}) - {amount_str} - {e['date']} (ID: {e['id']})"
        )

    total = calculate_total(expenses)
    total_str = format_currency(total)
    print(f"\n💰 Total spent: {total_str}")


def filter_by_category(expenses, category):
    return [e for e in expenses if e.get("category", "").lower() == category.lower()]


def display_income(incomes):
    if not incomes:
        print("\nNo income records found.")
        return

    print("\n--- Your Income Records ---")
    for idx, inc in enumerate(incomes, start=1):
        amount_str = format_currency(inc["amount"])
        print(
            f"{idx}. {inc['source']} - {amount_str} - {inc['date']} (ID: {inc['id']})"
        )

    total_income = calculate_total(incomes)
    total_income_str = format_currency(total_income)
    print(f"\n💰 Total income: {total_income_str}")


def summarize_expenses_by_month(expenses):
    if not expenses:
        print("\nNo expenses found.")
        return

    monthly_summary = {}

    for e in expenses:
        date_str = e["date"]
        month_key = get_month_key(date_str)
        amount = e["amount"]

        if month_key not in monthly_summary:
            monthly_summary[month_key] = 0

        monthly_summary[month_key] += amount

    print("\n--- Monthly Expense Summary ---")
    for month_key, total in sorted(monthly_summary.items()):
        total_str = format_currency(total)
        print(f"{month_key}: {total_str}")


def summarize_income_by_month(incomes):
    if not incomes:
        print("\nNo income records found.")
        return

    monthly_summary = {}

    for inc in incomes:
        date_str = inc["date"]
        month_key = get_month_key(date_str)
        amount = inc["amount"]

        if month_key not in monthly_summary:
            monthly_summary[month_key] = 0

        monthly_summary[month_key] += amount

    print("\n--- Monthly Income Summary ---")
    for month_key, total in sorted(monthly_summary.items()):
        total_str = format_currency(total)
        print(f"{month_key}: {total_str}")


def export_expenses_to_csv(expenses, filename="expenses_export.csv"):
    if not expenses:
        print("\nNo expenses to export.")
        return

    fieldnames = ["id", "title", "category", "amount", "date"]

    with open(filename, mode="w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        for e in expenses:
            row = {
                "id": e.get("id", ""),
                "title": e.get("title", ""),
                "category": e.get("category", "uncategorized"),
                "amount": e("amount", 0),
                "date": e.get("date", ""),
            }
            writer.writerow(row)
    print(f"\nExpenses exported to {filename} successfully.")


def export_income_to_csv(incomes, filename="income_export.csv"):
    if not incomes:
        print("\nNo income records to export.")
        return

    fieldnames = ["id", "source", "amount", "date"]

    with open(filename, mode="w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        for inc in incomes:
            row = {
                "id": inc.get("id", ""),
                "source": inc.get("source", ""),
                "amount": inc.get("amount", 0),
                "date": inc.get("date", ""),
            }
            writer.writerow(row)
    print(f"\nIncome records exported to {filename} successfully.")


def check_budget_status():
    budget = get_monthly_budget()

    if budget is None:
        print("\nNo monthly budget set.")
        return

    # Load all expenses
    expenses = list_expenses()


def main():
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            title = input("Enter title/description: ").strip()
            category = input("Enter category: ").strip()
            amount_str = input("Enter amount: ").strip()

            try:
                amount = float(amount_str)
            except ValueError:
                print("Invalid amount. Please enter a number.")
                continue

            add_expense(title, category, amount)
            print("Expense has been added. ✅")

        elif choice == "2":
            expenses = list_expenses()
            display_expenses(expenses)

        elif choice == "3":
            expenses = list_expenses()
            display_expenses(expenses)

            if not expenses:
                continue

            expense_id = input("Enter the ID of the expense to delete: ").strip()
            delete_expense(expense_id)
            print("Expense has been deleted. ✅")

        elif choice == "4":
            category = input("Enter category to filter by: ").strip()
            expenses = list_expenses()
            filtered_expenses = filter_by_category(expenses, category)
            display_expenses(filtered_expenses)

        elif choice == "5":
            source = input("Enter income source: ").strip()
            amount_str = input("Enter income amount: ").strip()

            try:
                amount = float(amount_str)
            except ValueError:
                print("Invalid amount. Please enter a number.")
                continue

            add_income(source, amount)
            print("Income has been added. ✅")

        elif choice == "6":
            incomes = list_income()
            display_income(incomes)

        elif choice == "7":
            expenses = list_expenses()
            incomes = list_income()

            total_expenses = calculate_total(expenses)
            total_income = calculate_total(incomes)

            balance = total_income - total_expenses

            total_income_str = format_currency(total_income)
            total_expenses_str = format_currency(total_expenses)
            balance_str = format_currency(balance)

            print("\n--- Balance Summary ---")
            print(f"Total Income:        {total_income_str}")
            print(f"Total Expenses:      {total_expenses_str}")
            print(f"Balance:             {balance_str}")

        elif choice == "8":
            expenses = list_expenses()
            summarize_expenses_by_month(expenses)

        elif choice == "9":
            incomes = list_income()
            summarize_income_by_month(incomes)

        elif choice == "10":
            expenses = list_expenses()
            export_expenses_to_csv(expenses)

        elif choice == "11":
            incomes = list_income()
            export_income_to_csv(incomes)

        elif choice == "12":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please select a valid option.")


if __name__ == "__main__":
    main()
