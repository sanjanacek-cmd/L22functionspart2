def add():
    number1 = int(input("enter a number"))
    number2 = int(input("enter another number"))
    total = number1 + number2
    print("the total is: ",total)
    
def subtract():
    num1 = int(input("enter a number to subtract  "))
    num2 = int(input("enter one more number  "))
    total2 = num1 - num2
    print("the total is:",total2)

def multiplication():
    numb1 = int(input("enter a number to multiply  "))
    numb2 = int(input("enter one more number  "))
    total3 = numb1 * numb2
    print("the total is:",total3)


def division():
    numbe1 = int(input("enter a number to divide  "))
    numbe2 = int(input("enter one more number  "))
    total4 = numbe1 / numbe2
    print("the total is:",total4)

print("welcome to my calculator")
print("what do you want to do")
print("1.add")
print("2.subtract")
print("3.multiply")
print("4.divide")

choice = input("Enter yout choice (1/2/3/4): ")

if choice == "1":
    add()

elif choice == "2":
    subtract()

elif choice == "3":
    multiplication()

elif choice == "4":
    division()

else:
    print("Invalid(cant use calculator)")









































