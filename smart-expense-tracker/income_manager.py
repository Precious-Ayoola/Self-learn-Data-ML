from database import load_income, save_income
import uuid
from datetime import datetime


def add_income(source, amount):
    incomes = load_income()

    income = {
        "id": str(uuid.uuid4()),
        "source": source,
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

    incomes.append(income)
    save_income(incomes)


def list_income():
    return load_income()
