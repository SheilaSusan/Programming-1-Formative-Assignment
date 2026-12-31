class Transaction:
    def __init__(self, date, amount, category, description, type):
        self.date = date
        self.amount = amount
        self.category = category
        self.description = description
        self.type = type