class Operator:
    def __init__(self, ID, talkingCharge, messageCost, networkCharge, discountRate):
        self.ID = ID
        self.talkingCharge = talkingCharge
        self.messageCost = messageCost
        self.networkCharge = networkCharge
        self.discountRate = discountRate

    def calculateTalkingCost(self, minute, customer):
        """
        розраховує вартість розмови, враховуючи вік клієнта
        """
        cost = minute * self.talkingCharge # вік для знижки (менше 18 або більше 65)
        if customer.age < 18 or customer.age > 65:
            cost *= (1 - self.discountRate)
        return cost

    def calculateMessageCost(self, quantity, customer, other):
        """
        Розраховує вартість повідомлень, враховуючи операторів обох клієнтів
        """
        cost = quantity * self.messageCost # чи клієнти використовують того ж оператора
        if customer.operator.ID == other.operator.ID:
            cost *= (1 - self.discountRate)
        return cost

    def calculateNetworkCost(self, amount):
        """
        розраховує вартість використання інтернету
        """
        return amount * self.networkCharge
    
    def getTalkingCharge(self):
        return self.talkingCharge

    def getMessageCost(self):
        return self.messageCost

    def getNetworkCharge(self):
        return self.networkCharge

    def getDiscountRate(self):
        return self.discountRate