# Personal Budget Tracker
# Author: Vanessa Bushman
# Expense class

class Expense:
    def __init__(self, name, amount, date, category, payment_method):
        self.name = name
        self.set_amount(amount)
        self.date = date
        self.category = category
        self.payment_method = payment_method

    def get_amount(self):
        return self.amount

    def set_amount(self, amount):
        if amount >= 0:
            self.amount = amount
        else:
            raise ValueError("Amount cannot be negative.")
