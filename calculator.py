def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b
def mod(a,b):
    return a%b
def fd(a,b):
    return a//b
def pov(a,b):
    return a**b

a=int(input("Enter first number :"))
op=input("Enter operator (+, -, *, /, %, //, **) :")
b=int(input("Enter second number :"))

match op:
    case "+":
        print(add(a,b))
    case "-":
        print(sub(a,b))
    case "*":
        print(mul(a,b))
    case "/":
        print(div(a,b))
    case "%":
        print(mod(a,b))
    case "//":
        print(fd(a,b))
    case "**":
        print(pov(a,b))
    case _:
        print("Invalid operator !")
