import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
from datetime import date

FILE_NAME = "expenses.csv"
CATEGORIES = ["Food", "Transport", "Shopping", "Education", "Entertainment", "Other"]

def load_expenses():
    expenses = []
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    expenses.append(row)
        except (OSError, csv.Error):
            messagebox.showerror("File Error", "Could not read the expense file.")
    return expenses

def save_expense(expense):
    file_exists = os.path.exists(FILE_NAME)
    try:
        with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
            fields = ["date", "amount", "category", "description"]
            writer = csv.DictWriter(file, fieldnames=fields)
            if not file_exists or os.path.getsize(FILE_NAME) == 0:
                writer.writeheader()
            writer.writerow(expense)
        return True
    except OSError:
        messagebox.showerror("File Error", "Could not save the expense.")
        return False

def calculate_total(expenses):
    return sum(float(item["amount"]) for item in expenses)

class ExpenseTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Expense Tracker")
        self.root.geometry("760x540")
        self.root.minsize(680, 480)
        self.root.configure(bg="#f3f6fa")
        self.expenses = load_expenses()
        self.create_widgets()
        self.refresh_table()

    def create_widgets(self):
        title = tk.Label(
            self.root,
            text="Student Expense Tracker",
            font=("Arial", 22, "bold"),
            bg="#f3f6fa",
            fg="#17324d"
        )
        title.pack(pady=(18, 4))

        subtitle = tk.Label(
            self.root,
            text="Record and monitor your daily spending",
            font=("Arial", 10),
            bg="#f3f6fa",
            fg="#64748b"
        )
        subtitle.pack(pady=(0, 14))

        form = tk.Frame(self.root, bg="white", padx=16, pady=14)
        form.pack(fill="x", padx=22)

        tk.Label(form, text="Amount", bg="white", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky="w")
        tk.Label(form, text="Category", bg="white", font=("Arial", 10, "bold")).grid(row=0, column=1, sticky="w", padx=(12, 0))
        tk.Label(form, text="Description", bg="white", font=("Arial", 10, "bold")).grid(row=0, column=2, sticky="w", padx=(12, 0))

        self.amount_entry = ttk.Entry(form, width=16)
        self.amount_entry.grid(row=1, column=0, sticky="ew", pady=(5, 0))

        self.category_box = ttk.Combobox(form, values=CATEGORIES, state="readonly", width=16)
        self.category_box.grid(row=1, column=1, sticky="ew", padx=(12, 0), pady=(5, 0))
        self.category_box.set("Food")

        self.description_entry = ttk.Entry(form, width=28)
        self.description_entry.grid(row=1, column=2, sticky="ew", padx=(12, 0), pady=(5, 0))

        add_button = ttk.Button(form, text="Add Expense", command=self.add_expense)
        add_button.grid(row=1, column=3, padx=(14, 0), pady=(5, 0))

        form.columnconfigure(2, weight=1)

        list_frame = tk.Frame(self.root, bg="#f3f6fa")
        list_frame.pack(fill="both", expand=True, padx=22, pady=16)

        tk.Label(
            list_frame,
            text="Expense History",
            font=("Arial", 13, "bold"),
            bg="#f3f6fa",
            fg="#17324d"
        ).pack(anchor="w", pady=(0, 8))

        columns = ("date", "amount", "category", "description")
        self.table = ttk.Treeview(list_frame, columns=columns, show="headings", height=11)
        self.table.heading("date", text="Date")
        self.table.heading("amount", text="Amount")
        self.table.heading("category", text="Category")
        self.table.heading("description", text="Description")
        self.table.column("date", width=105, anchor="center")
        self.table.column("amount", width=100, anchor="center")
        self.table.column("category", width=130, anchor="center")
        self.table.column("description", width=300)

        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=scrollbar.set)
        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        bottom = tk.Frame(self.root, bg="#17324d", padx=18, pady=13)
        bottom.pack(fill="x", side="bottom")

        self.total_label = tk.Label(
            bottom,
            text="Total Spending: 0.00",
            font=("Arial", 15, "bold"),
            bg="#17324d",
            fg="white"
        )
        self.total_label.pack(side="left")

        clear_button = ttk.Button(bottom, text="Clear Fields", command=self.clear_fields)
        clear_button.pack(side="right")

    def add_expense(self):
        amount_text = self.amount_entry.get().strip()
        category = self.category_box.get().strip()
        description = self.description_entry.get().strip()

        try:
            amount = float(amount_text)
            if amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Invalid Amount", "Enter an amount greater than zero.")
            self.amount_entry.focus()
            return

        if not category:
            messagebox.showwarning("Missing Category", "Please choose a category.")
            return

        if not description:
            messagebox.showwarning("Missing Description", "Please enter a description.")
            self.description_entry.focus()
            return

        expense = {
            "date": date.today().isoformat(),
            "amount": f"{amount:.2f}",
            "category": category,
            "description": description
        }

        if save_expense(expense):
            self.expenses.append(expense)
            self.refresh_table()
            self.clear_fields()
            messagebox.showinfo("Saved", "Expense added successfully.")

    def refresh_table(self):
        for row in self.table.get_children():
            self.table.delete(row)

        for expense in self.expenses:
            self.table.insert(
                "",
                "end",
                values=(
                    expense["date"],
                    f'{float(expense["amount"]):.2f}',
                    expense["category"],
                    expense["description"]
                )
            )

        total = calculate_total(self.expenses)
        self.total_label.config(text=f"Total Spending: {total:.2f}")

    def clear_fields(self):
        self.amount_entry.delete(0, tk.END)
        self.description_entry.delete(0, tk.END)
        self.category_box.set("Food")
        self.amount_entry.focus()

if __name__ == "__main__":
    window = tk.Tk()
    app = ExpenseTracker(window)
    window.mainloop()
