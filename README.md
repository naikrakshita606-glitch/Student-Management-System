# Student Management System

A beginner-friendly, menu-driven Python application for storing student
records in an SQLite database. It uses only Python's standard library, so
there are no packages to install.

## Project files

- `main.py` contains the menu, user input, and messages.
- `database.py` contains the functions that create and work with the database.
- `students.db` is created automatically beside `database.py` the first time
  the program runs. It is not included in Git.

## Run in VS Code

1. Open the `Student-Management-System` folder in VS Code.
2. Select an installed Python interpreter using **Python: Select Interpreter**
   from the Command Palette (`Ctrl+Shift+P`).
3. Open the integrated terminal (**Terminal > New Terminal**).
4. Run:

   ```text
   python main.py
   ```

   On some Windows installations, use `py main.py` instead.
5. Choose a menu option and follow the prompts. Choose **6** to exit.

You can also open `main.py` and select **Run Python File** in VS Code.

## What the program does

1. **Initialize the database:** `main.py` calls `initialize_database()` when
   the application starts. `database.py` creates the `students` table if it
   does not already exist.
2. **Add a student:** enter a positive whole-number ID, name, email, and
   course. IDs must be unique.
3. **Display students:** see all records, ordered by ID.
4. **Search by ID:** show the matching record, or a message if it does not
   exist.
5. **Update a student:** enter the ID and the new name, email, and course.
6. **Delete a student:** enter the ID to remove that record.

Student IDs are stored as integers. The program checks for invalid IDs,
missing details, and basic email input errors. SQLite errors, including
duplicate IDs, are reported in the terminal.

## How the code is organized

`main.py` handles the application flow: it prints the menu, reads and checks
input, calls database functions, and displays results. `database.py` handles
SQLite connections and SQL queries. Keeping these responsibilities separate
makes the code easier to understand and change.

The database functions use SQL placeholders for user-provided values. SQLite
stores the data locally in `students.db`, so records remain available after
the program closes.
