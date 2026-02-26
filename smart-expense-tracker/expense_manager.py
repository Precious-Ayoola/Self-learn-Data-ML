from database import load_data, save_data
import uuid
from datetime import datetime


def add_expense(title, category, amount):
    expenses = load_data()

    expense = {
        "id": str(uuid.uuid4()),
        "title": title,
        "category": category,
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

    expenses.append(expense)
    save_data(expenses)


def list_expenses():
    return load_data()


def delete_expense(expense_id):
    expenses = load_data()
    expenses = [e for e in expenses if e["id"] != expense_id]
    save_data(expenses)
