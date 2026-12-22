# This is a sample Python script.

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.

from tracker import (
    add_habit,
    calculate_progress,
    complete_habit,
    delete_habit,
    view_habits,
)


def main():
    while True:
        print("\n==============================")
        print("        HABIT TRACKER")
        print("==============================")
        print("1. Add a new habit")
        print("2. View all habits")
        print("3. Mark habit as completed")
        print("4. View completion progress")
        print("5. Delete a habit")
        print("6. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            name = input("Enter habit name: ").strip()

            if not name:
                print("Habit name cannot be empty.")
            elif add_habit(name):
                print("Habit successfully added!")
            else:
                print("Habit already exists.")

        elif choice == "2":
            habits = view_habits()

            if not habits:
                print("No habits found.")
            else:
                for i, habit in enumerate(habits, start=1):
                    print(f"{i}. {habit['name']}")

        elif choice == "3":
            habits = view_habits()

            for i, habit in enumerate(habits, start=1):
                print(f"{i}. {habit['name']}")

            try:
                index = int(input("Select habit: ")) - 1

                if complete_habit(index):
                    print("Habit marked as completed!")
                else:
                    print("Invalid habit selection.")

            except ValueError:
                print("Please enter a valid number.")

        elif choice == "4":
            habits = view_habits()

            for i, habit in enumerate(habits, start=1):
                completed = calculate_progress(i - 1)
                print(f"{habit['name']}: {completed} completed days")

        elif choice == "5":
            habits = view_habits()

            for i, habit in enumerate(habits, start=1):
                print(f"{i}. {habit['name']}")

            try:
                index = int(input("Select habit to delete: ")) - 1

                if delete_habit(index):
                    print("Habit deleted!")
                else:
                    print("Invalid habit selection.")

            except ValueError:
                print("Please enter a valid number.")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
