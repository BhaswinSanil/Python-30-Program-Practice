def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b==0:
        print("Divisio by zero not possible")
        return
    else:
        return a/b

a=int(input("Enter a: "))
b=int(input("Enter b: "))
op=input("Enter the operator(+,-,*,/): ")[0]
match op:
    case "+":
        print(add(a,b))
    case "-":
        print(sub(a,b))
    case "*":
        print(mul(a,b))
    case "/":
        print(round(div(a,b),3))
    case _:
        print("Invalid operator: ")
