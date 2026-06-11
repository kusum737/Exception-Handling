try:
    age=int(input("Enter a valid age: "))
    if age<18:
        print("not eligible for voting")
    else:
        print("eligibe for voting!!")
finally:
    print("Thank you")