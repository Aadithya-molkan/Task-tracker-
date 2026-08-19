"""A small, beginner-friendly command-line to-do list application."""

import json
from pathlib import Path


TASKS_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    """Load saved tasks from the JSON file, or return an empty list."""
    if not TASKS_FILE.exists():
        return []

    try:
        with TASKS_FILE.open("r", encoding="utf-8") as file:
            tasks = json.load(file)
        return tasks if isinstance(tasks, list) else []
    except (json.JSONDecodeError, OSError):
        print("Could not read the saved tasks. Starting with an empty list.")
        return []


def save_tasks(tasks):
    """Save the current list of tasks to the JSON file."""
    try:
        with TASKS_FILE.open("w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=2)
    except OSError:
        print("Could not save your tasks.")


def add_task(tasks):
    """Ask for a task name and add it to the list as pending."""
    task_name = input("Enter a task: ").strip()
    if not task_name:
        print("Task names cannot be empty.")
        return

    tasks.append({"title": task_name, "completed": False})
    save_tasks(tasks)
    print("Task added.")


def choose_task(tasks, action):
    """Return the task selected by its number, or None for invalid input."""
    if not tasks:
        print("There are no tasks yet.")
        return None

    show_tasks(tasks)
    try:
        task_number = int(input(f"Enter the task number to {action}: "))
        if not 1 <= task_number <= len(tasks):
            raise ValueError
    except ValueError:
        print("Please enter a valid task number.")
        return None

    return tasks[task_number - 1]


def complete_task(tasks):
    """Mark the selected task as complete and save the change."""
    task = choose_task(tasks, "complete")
    if task is None:
        return

    if task["completed"]:
        print("That task is already complete.")
        return

    task["completed"] = True
    save_tasks(tasks)
    print("Task marked as complete.")


def delete_task(tasks):
    """Delete the selected task and save the change."""
    task = choose_task(tasks, "delete")
    if task is None:
        return

    tasks.remove(task)
    save_tasks(tasks)
    print("Task deleted.")


def show_tasks(tasks):
    """Print every task with its number and current status."""
    print("\nYour Tasks")
    print("----------")
    if not tasks:
        print("No tasks found.")
        return

    for number, task in enumerate(tasks, start=1):
        status = "Done ✔️" if task["completed"] else "Pending ✅"
        print(f"{number}. {task['title']} - {status}")


def display_menu():
    """Display the actions available to the user."""
    print("\nTo-Do List")
    print("==========")
    print("1. Add task")
    print("2. Complete task")
    print("3. Delete task")
    print("4. Show tasks")
    print("5. Exit")


def main():
    """Run the menu until the user chooses to exit."""
    tasks = load_tasks()
    print("Welcome to your To-Do List!")

    while True:
        display_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            complete_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            show_tasks(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose a number from 1 to 5.")


if __name__ == "__main__":
    main()