try:
    num=int(input("enter a number: "))
    result=100/num
    print(f"Result: {result}")
except ZeroDivisionError:
    print("Can not divided by any number by 0")
except ValueError:
    print("only enter number")
    