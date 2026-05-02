#SIMPLE CALCULATOR
a=int(input("enter first number:"))
b=int(input("enter second number:"))
operation=input("enter what operation you want to perform with a and b: +,-,*,/")
if operation == "+":
    result=a+b
    print(f"the final result is :{result}")
elif operation == "-":
    result=a-b
    print(f"the final result is:{result}")
elif operation == "*":
    result=a*b
    print(f"the final result is:{result}")
elif operation == "/":
    if b==0:
        print("Error: cannot divide by zero")
    else:
        result=a/b
        print(f"the final result is:{result}")
else:
    print("sorry, invalid operation entered")

