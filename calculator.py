num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
ope = input("Enter the operator eg + - * /: ")

if ope == "+":
    result= num1 + num2
    print("The sum of", num1, "and", num2, "is", result)
elif ope == "-":
    result= num1 - num2
    print("The difference between", num1, "and", num2, "is", result)
elif ope == "*":
    result= num1 * num2
    print("The product of", num1, "and", num2, "is", result)
elif ope == "/":
    if num2 == 0:
        print("Error: Cannot divide by zero")
    else:
        result= num1 / num2
        print("The quotient of", num1, "and", num2, "is", result)
else:
    print("Error: Invalid operator. Please use +, -, *, or /")