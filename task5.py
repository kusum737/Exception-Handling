try:
    balance=5000
    amt=int(input("Enter the amount: "))
    if amt>balance:
        raise Exception("Insufficient balance!! ")
    balance=balance-amt
    print("Remainig balance: ",balance)
except Exception as e:
    print(e)