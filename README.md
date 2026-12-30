# Student Expense Tracker

## Project Description

Student Expense Tracker is a small Python desktop application that helps students record and monitor their daily spending. Users can enter an amount, choose an expense category, add a short description, and view their expense history and total spending.

## Features

- Add an expense with a date, amount, category, and description
- Choose from Food, Transport, Shopping, Education, Entertainment, and Other
- View saved expenses in a table
- Calculate total spending automatically
- Save records in a CSV file so they remain available after the program closes
- Validate amounts and required fields

## Requirements

- Python 3
- Tkinter (usually included with standard Python installations)

## How to Run

1. Download or clone this project.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python main.py
   ```

   On some systems, use `python3 main.py`.

## How to Run the Tests

Run:

```bash
python -m unittest test_expense.py
```

The tests check the total of two expenses, an empty expense list, and decimal amounts.

## Files

- `main.py` - starts the application and contains the GUI and expense functions
- `expenses.csv` - stores expense records; it is created when the first expense is saved
- `test_expense.py` - contains automated tests
- `README.md` - project instructions and documentation

## Group Member Roles

Replace the placeholders with your actual names.

- Member 1: GUI design and interface testing
- Member 2: Expense input, validation, and total calculation
- Member 3: CSV storage, automated tests, and documentation

All group members should review the complete program and understand how its features work.

## Example Test Record

| Test | Input | Expected Result |
|---|---|---|
| 1 | Add 50.00 and 30.00 | Total is 80.00 |
| 2 | No expenses | Total is 0 |
| 3 | Add 12.50 and 7.25 | Total is 19.75 |
| 4 | Enter 0 or a negative amount | Application rejects the amount |
