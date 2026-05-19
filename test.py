def add(a,b):
    return a + b
def sub(a,b):
    return a - b
def multiplication(a,b):
    return a*b
def div(a,b):
    return a/b
try:
    a= int(input("a:"))
    b= int(input("b:"))
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    choice= input("Enter your choice: ")
    if choice=="1":
        print(add(a,b))
    elif choice=="2":
        print(sub(a,b))
    elif choice=="3":
        print(multiplication(a,b))
    elif choice=="4":
        print(div(a,b))
    else:
        print("Invalid choice!")
except ValueError:
    print("Please enter a valid value!")
except ZeroDivisionError:
    print("ZeroDivisionError")