class Transaction:
    def __init__(self, date, amount, category, description, type):
        self.date = date
        self.amount = amount
        self.category = category
        self.description = description
        self.type = type

class Income(Transaction):
    def __init__(self, date, amount, category, description):
        super().__init__(date, amount, category, description, "Income")

class Expense(Transaction):
    def __init__(self, date, amount, category, description):
        super().__init__(date, amount, category, description, "Expense")