operator=int(input("Enter 1 for addition, 2 for subtraction: "))
mathNum1=int(input("Enter your first number: "))
mathNum2=int(input("Enter your second number: "))

def addition(num1,num2):
    return num1+num2

def subtraction(num1,num2):
    return num1-num2

if operator==1:
    print("The result of addition is: ", addition(mathNum1,mathNum2))
elif operator==2:
    print("The result of subtraction is: ", subtraction(mathNum1,mathNum2))