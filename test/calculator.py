
num1 = float(input("Enter a number: "))
num2 = float(input("Enter another number: "))

def add (num1, num2):
    return num1 + num2

def multiply (num1, num2):
    return num1 * num2

def divide (num1, num2):
    return num1 / num2

def substract (num1, num2):
    return num1 - num2

def choices(operator):
    match operator:
        case "1":
            print(f"Result: {add(num1,num2)}")
        case "2":
            print(f"Result: {substract(num1,num2)}")
        case "3":
            print(f"Result: {multiply(num1,num2)}")
        case "4":
            print(f"Result: {divide(num1,num2)}")

operator = input("Pick and operator: ")
choices(operator)
