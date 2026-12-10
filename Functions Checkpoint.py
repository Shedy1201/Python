num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
Calculator = input("Enter the Calculator you want to perform (+, -, *, /): ")

if Calculator == "+":
    result = num1 + num2
    print(f"The result of {num1} + {num2} is: {result}")
elif Calculator == "-":
    result = num1 - num2
    print(f"The result of {num1} - {num2} is: {result}")
elif Calculator == "*":
    result = num1 * num2
    print(f"The result of {num1} * {num2} is: {result}")
elif Calculator == "/":
    result = num1 / num2
    print(f"The result of {num1} / {num2} is: {result}")
else:
    print("Invalid Calculator. Please enter one of the following: +, -, *, /.")
    