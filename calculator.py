number1 = float(input("Enter The First Number: "))
operations = input("operations (+, -, *, /): ")
number2 = float(input("Enter The second number: "))
if operations == "+":
    print(number1 + number2)
elif operations == "-":
    print(number1 - number2)
elif operations == "*":
    print(number1 * number2)
elif operations == "/":
    if number2 == 0:
        print("Cannot divide by zero")
    else:
        print(number1 / number2)
else:
    print("Invalid operation")
