from datetime import date

from storage import load_habits, save_habits


def add_habit(name):
    habits = load_habits()

    if any(habit["name"].lower() == name.lower() for habit in habits):
        return False

    new_habit = {
        "name": name,
        "completed_dates": []
    }

    habits.append(new_habit)
    save_habits(habits)
    return True


def view_habits():
    return load_habits()


def complete_habit(index):
    habits = load_habits()

    if index < 0 or index >= len(habits):
        return False

    today = str(date.today())

    if today not in habits[index]["completed_dates"]:
        habits[index]["completed_dates"].append(today)

    save_habits(habits)
    return True


def calculate_progress(index):
    habits = load_habits()

    if index < 0 or index >= len(habits):
        return None

    completed = len(habits[index]["completed_dates"])
    return completed


def delete_habit(index):
    habits = load_habits()

    if index < 0 or index >= len(habits):
        return False

    habits.pop(index)
    save_habits(habits)
    return True

# def unsafe_example(user_input):
#     return eval(user_input)