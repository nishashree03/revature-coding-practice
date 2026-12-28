a = int(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /): ")
b = int(input("Enter second number: "))
match operator:
    case "+":
        print("Result:", a + b)
    case "-":
        print("Result:", a - b)
    case "*":
        print("Result:", a * b)
    case "/":
        if b != 0:
            print("Result:", a / b)
        else:
            print("Division by zero is not possible")
    case _:
        print("Invalid Operator")
