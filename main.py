from customer import Customer
from mboperator import Operator
from bill import Bill

def main():
    customers = []
    operators = []
    bills = []

    bill1 = Bill(limitingAmount=500.0)
    bill2 = Bill(limitingAmount=300.0)
    bills.append(bill1)
    bills.append(bill2)

    op1 = Operator(ID=0, talkingCharge=0.5, messageCost=0.1, networkCharge=0.2, discountRate=0.1)
    op2 = Operator(ID=1, talkingCharge=0.6, messageCost=0.15, networkCharge=0.25, discountRate=0.05)
    operators.append(op1)
    operators.append(op2)
    
    # клієнт 1 
    cust1 = Customer(ID=0, name="Peter", age=25, operator=op1, bill=bill1)
    # клієнт 2
    cust2 = Customer(ID=1, name="Anna", age=16, operator=op1, bill=bill2)
    # клієнт 3
    cust3 = Customer(ID=2, name="Maria", age=70, operator=op2, bill=bill1)

    customers.append(cust1)
    customers.append(cust2)
    customers.append(cust3)

    print("--- call simulation ---")
    cust1.talk(minute=10, other=cust2)  # дзвінок між клієнтами одного оператора, знижка за віком не застосовується
    cust2.talk(minute=10, other=cust1)  # дзвінок, Anna отримає знижку
    cust3.talk(minute=20, other=cust1)  # дзвінок між різними операторами, Maria отримає знижку за віком

    print("\n--- message simulation ---")
    # Maria та Peter використовують того ж оператора, тому буде знижка
    cust2.message(quantity=5, other=cust1)
    # Peter та Anna використовують різних операторів, знижки немає
    cust1.message(quantity=5, other=cust3)

    print("\n--- internet simulation ---")
    cust1.connection(amount=50.0)
    cust2.connection(amount=100.0)

    print("\n--- account status ---")
    print(f"Current debt of Peter (account 1): {cust1.bill.getCurrentDebt()}")
    print(f"Current debt of Anna (account 2): {cust2.bill.getCurrentDebt()}")
    print(f"Current debt of Maria (account 3): {cust3.bill.getCurrentDebt()}")

    # оплата та зміна ліміту
    print("\n--- payment simulation ---")
    cust1.bill.pay(amount=50.0)
    print(f"After payment, debt of Peter: {cust1.bill.getCurrentDebt()}")

    # зміна оператора
    print("\n--- change operator ---")
    cust1.changeOperator(op2)
    cust1.talk(minute=10, other=cust2) # тепер Peter говорить з іншим оператором

if __name__ == "__main__":
    main()