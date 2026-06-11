try:
    num1=int(input("enter the any 1st number: "))
    num2=int(input("enter the any 2nd number: "))
    result=num1/num2
    print(f"Result:{result}")
except ZeroDivisionError:
    print("can no divide")
except ValueError:
    print("Program Ended")    
    