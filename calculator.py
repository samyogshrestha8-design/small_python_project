import main
def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def multi(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Cannot divide by zero!"
    return a / b
def main():
    while True:
        print("\n===== Calculator =====")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")

        if choice == "5":
            print("Thank you for using the calculator!")
            
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice!")
            continue

        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == "1":
            print("Result:", add(num1, num2))
        elif choice == "2":
            print("Result:", sub(num1, num2))
        elif choice == "3":
            print("Result:", multi(num1, num2))
        elif choice == "4":
            print("Result:", div(num1, num2))
if __name__ == "__main__":
    main()
