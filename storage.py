
import json
import os

# Path of JSON file
FILE_PATH = "data/expenses.json"


def load_data():
    """
    Load all expenses from JSON file.
    Returns a list of expenses.
    """

    # If file doesn't exist
    if not os.path.exists(FILE_PATH):
        return []

    # If file exists but is empty
    if os.path.getsize(FILE_PATH) == 0:
        return []

    try:
        with open(FILE_PATH, "r") as file:
            return json.load(file)

    except json.JSONDecodeError:
        print("⚠ Error: JSON file is corrupted.")
        return []


def save_data(expenses):
    """
    Save expense list into JSON file.
    """

    with open(FILE_PATH, "w") as file:
        json.dump(expenses, file, indent=4)