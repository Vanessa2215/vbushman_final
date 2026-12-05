# Personal Budget Tracker
# Author: Vanessa Bushman
# Database connection and expense management
# AI assistance used for SQLite setup, functions, and code organization.

import sqlite3


def create_table():
    conn = sqlite3.connect("Final.db")

    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            expense_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            amount REAL NOT NULL,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            payment_method TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_expense(expense):
    conn = sqlite3.connect("Final.db")

    conn.execute("""
        INSERT INTO expenses
        (name, amount, date, category, payment_method)
        VALUES (?, ?, ?, ?, ?)
    """, (expense.name, expense.get_amount(),
          expense.date, expense.category,
          expense.payment_method))

    conn.commit()
    conn.close()


def get_expenses():
    conn = sqlite3.connect("Final.db")

    cursor = conn.execute("SELECT * FROM expenses")
    expenses = cursor.fetchall()

    conn.close()
    return expenses


def update_expense(expense_id, expense):
    conn = sqlite3.connect("Final.db")

    conn.execute("""
        UPDATE expenses
        SET name = ?, amount = ?, date = ?,
            category = ?, payment_method = ?
        WHERE expense_id = ?
    """, (expense.name, expense.get_amount(),
          expense.date, expense.category,
          expense.payment_method, expense_id))

    conn.commit()
    conn.close()


def delete_expense(expense_id):
    conn = sqlite3.connect("Final.db")

    conn.execute("""
        DELETE FROM expenses
        WHERE expense_id = ?
    """, (expense_id,))

    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_table()
