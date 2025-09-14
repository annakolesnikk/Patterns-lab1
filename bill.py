class Bill:
    def __init__(self, limitingAmount):
        self.limitingAmount = limitingAmount
        self.currentDebt = 0.0

    def check(self, amount):
        """
        перевіряє, чи не буде перевищено ліміт боргу.
        True якщо ліміт не буде перевищено і False в іншому випадку."""
        return self.currentDebt + amount <= self.limitingAmount

    def add(self, amount):
        """
        додає суму до поточного боргу.
        """
        self.currentDebt += amount

    def pay(self, amount):
        """
        сплачує частину боргу.
        """
        self.currentDebt -= amount
        if self.currentDebt < 0:
            self.currentDebt = 0  # щоб борг не став від'ємним

    def changeTheLimit(self, amount):
        """
        змінює граничну суму боргу.
        
        """
        self.limitingAmount = amount

    def getLimitingAmount(self):
        """
        повертає граничну суму боргу.
        """
        return self.limitingAmount

    def getCurrentDebt(self):
        """
        повертає поточний борг.
        """
        return self.currentDebt