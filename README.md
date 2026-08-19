# To-Do List

A beginner-friendly, text-based task manager written in Python. Add tasks, mark them as done, delete them, and view their status from a simple menu. Tasks are stored in `tasks.json`, so they remain available the next time the app runs.

## Project Overview

The application is built with Python's standard library and keeps its behavior in small, easy-to-read functions:

- Add a pending task.
- Mark a task as complete.
- Delete a task.
- Show all tasks with numbered `Pending ✅` or `Done ✔️` statuses.
- Handle empty task names, invalid menu choices, invalid task numbers, and unreadable JSON.

## How to Run

1. Install Python 3.8 or newer.
2. Open a terminal in this project directory.
3. Run:

	```bash
	python todo.py
	```

The first saved task creates `tasks.json` automatically. The file is intentionally ignored by version control because it contains your personal task data.

## Example Screenshots

The interface looks like this when run in a terminal:

```text
To-Do List
==========
1. Add task
2. Complete task
3. Delete task
4. Show tasks
5. Exit
Choose an option: 4

Your Tasks
----------
1. Learn Python - Pending ✅
2. Build a to-do app - Done ✔️
```

This text example can be copied into a terminal or documentation image tool to create a screenshot for a presentation.

## Future Improvements

- Add a graphical interface with Tkinter.
- Create a web version with Flask.
- Add task due dates, priorities, and categories.
- Add search and task sorting.