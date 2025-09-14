from mboperator import Operator
from bill import Bill

class Customer:
    def __init__(self, ID, name, age, operator, bill):
        self.ID = ID
        self.name = name
        self.age = age
        self.operator = operator
        self.bill = bill

    def talk(self, minute, other):
        """
        клієнт розмовляє з іншим клієнтом
        """
        cost = self.operator.calculateTalkingCost(minute, self)
        if self.bill.check(cost):
            self.bill.add(cost)
            print(f"{self.name} successfully talked to {other.name} for {minute} minutes.")
        else:
            print(f"Error: {self.name} cannot make a call, debt limit exceeded.")

    def message(self, quantity, other):
        """
        клієнт надсилає повідомлення
        """
        cost = self.operator.calculateMessageCost(quantity, self, other)
        if self.bill.check(cost):
            self.bill.add(cost)
            print(f"{self.name} successfully sent {quantity} messages.")
        else:
            print(f"Error: {self.name} cannot send messages, debt limit exceeded.")

    def connection(self, amount):
        """
        клієнт підключається до інтернету
        """
        cost = self.operator.calculateNetworkCost(amount)
        if self.bill.check(cost):
            self.bill.add(cost)
            print(f"{self.name} successfully used {amount} MB of internet.")
        else:
            print(f"Error: {self.name} cannot connect to the internet, debt limit exceeded.")

    def changeOperator(self, new_operator):
        """
        змінює оператора клієнта
        """
        self.operator = new_operator
        print(f"{self.name} successfully changed operator.")

    # гетери та сетери для age, operator, bill
    def getAge(self):
        return self.age

    def setAge(self, age):
        self.age = age

    def getOperator(self):
        return self.operator

    def setOperator(self, operator):
        self.operator = operator
        
    def getBill(self):
        return self.bill

    def setBill(self, bill):
        self.bill = bill