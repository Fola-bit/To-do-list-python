# Python To-Do List

A small command-line to-do list written in Python. This was an early programming project that helped me practise using lists, loops, functions, conditional statements and user input.

## Features

- Add a task to the list.
- Display the tasks currently stored.
- Remove a task by selecting its number.
- Exit the program.

## Requirements

- Python 3
- No external libraries are required.

## Run the program

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python todo.py
```

Depending on your system, you may need to use `python3 todo.py` instead.

## How it works

The program stores tasks in a Python list while it is running. A menu lets the user choose whether to add, view or remove tasks. When removing a task, the program displays numbered entries so the user can select the one to delete.

## What I practised

- Defining and calling a function.
- Using a list to store multiple values.
- Repeating a menu with a `while` loop.
- Using `if` and `elif` statements to handle menu choices.
- Using `enumerate()` to display numbered tasks.
- Removing an item from a list with `pop()`.

## Current limitations and possible improvements

- Tasks are only stored while the program is running; they are not saved when it closes.
- The program expects numeric menu and task selections, so non-numeric input can cause an error.
- Input validation and saving tasks to a file would be useful next improvements.

