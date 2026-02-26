#  Creates new file
# Loads existing expense from file
# Saves new expense

import json  # -- import json module to save and read data
import os  # -- Checking if the file exists

DB_FILE = "data.json"  # -- Database file name(Expenses will be saved here)
INCOME_DB_FILE = "income.json"
SETTINGS_FILE = "settings.json"


def load_data():  # -- Function definition
    if not os.path.exists(DB_FILE):  # -- does data exist? If not return nil
        return []

    with open(DB_FILE, "r") as f:  # -- Open file in read mode
        return json.load(
            f
        )  # -- Load and convert data into python list so our app can use it


def save_data(data):
    with open(DB_FILE, "w") as f:  # -- Open in write mode
        json.dump(data, f, indent=4)  # --save into clean format


def load_income():
    if not os.path.exists(INCOME_DB_FILE):
        return []

    with open(INCOME_DB_FILE, "r") as f:
        return json.load(f)


def save_income(data):
    with open(INCOME_DB_FILE, "w") as f:
        json.dump(data, f, indent=4)


def load_settings():
    if not os.path.exists(SETTINGS_FILE):
        return {}

    with open(SETTINGS_FILE, "r") as f:
        return json.load(f)


def save_settings(settings):
    with open(SETTINGS_FILE, "w") as f:
        json.dump(settings, f, indent=4)
