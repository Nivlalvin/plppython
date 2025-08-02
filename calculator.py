num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
ope = input("Enter the operator eg + - * /: ")

if ope == "+":
    print("The sum of", num1, "and", num2, "is", num1 + num2)
elif ope == "-":
    print("The difference between", num1, "and", num2, "is", num1 - num2)
elif ope == "*":
    print("The product of", num1, "and", num2, "is", num1 * num2)
elif ope == "/":
    print("The quotient of", num1, "and", num2, "is", num1 / num2)