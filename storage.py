import json
import os

DATA_FILE = "data/habits.json"


def load_habits():
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r") as file:
            habits = json.load(file)

        if not isinstance(habits, list):
            raise ValueError("Invalid habit data: expected a list.")

        return habits

    except json.JSONDecodeError as error:
        raise ValueError(
            "Habit data is corrupted. Please check habits.json."
        ) from error


def save_habits(habits):
    os.makedirs("data", exist_ok=True)

    with open(DATA_FILE, "w") as file:
        json.dump(habits, file, indent=4)