def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    return a / b

def mod(a, b):
    return a % b

def floor_div(a, b):
    return a // b

def power(a, b):
    return a ** b

def calculator():

    try:
        a = int(input("Enter first number: "))
        op = input("Enter operator (+, -, *, /, %, //, **): ")
        b = int(input("Enter second number: "))
    except ValueError:
        print("Invalid number! Please enter a valid number.")
        return

    match op:
        case "+":
            print("Result:", add(a, b))

        case "-":
            print("Result:", sub(a, b))

        case "*":
            print("Result:", mul(a, b))

        case "/":
            if b == 0:
                print("Cannot divide by zero!")
            else:
                print("Result:", div(a, b))

        case "%":
            if b == 0:
                print("Cannot divide by zero!")
            else:
                print("Result:", mod(a, b))

        case "//":
            if b == 0:
                print("Cannot divide by zero!")
            else:
                print("Result:", floor_div(a, b))

        case "**":
            print("Result:", power(a, b))

        case _:
            print("Invalid operator!")
            
calculator()