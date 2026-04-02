def Add():
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    sum = num1 + num2
    print("The sum of", num1, "and", num2, "is", sum)

def Subtract():
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    diff = num1 - num2
    print("The difference of", num1, "and", num2, "is", diff)
    
def Multiply():
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    product = num1 * num2
    print("The product of", num1, "and", num2, "is", product)
    
def Divide():
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    if num2 != 0:
        div = num1 / num2
        print("The division of", num1, "by", num2, "is", div)
    else:
        print("Error: Division by zero is not allowed.")


while True:
    print("Welcome to simple calculator\n1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Exit")
    choice = input("Enter your choice (1-5): ")
    
    if choice == '1':
        Add()
        
    elif choice == '2':
        Subtract()
        
    elif choice == '3':
        Multiply()
        
    elif choice == '4':
        Divide()
        
    elif choice == '5':
        print("Exiting the calculator. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 5.")