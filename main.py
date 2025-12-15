from calculator import add, subtract, multiply, divide
import sys

def show_menu():
    print("\n=== PYTHON CALCULATOR ===")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("5. Exit")

def get_float_input(prompt):
    """Safe float input with error handling."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

def main():
    while True:
        show_menu()
        choice = input("Enter choice (1-5): ").strip()
        
        if choice == '5':
            print("Thanks for using Python Calculator!")
            sys.exit(0)
        
        if choice in ('1', '2', '3', '4'):
            print("\n--- Calculation ---")
            num1 = get_float_input("First number: ")
            num2 = get_float_input("Second number: ")
            
            if choice == '1':
                result = add(num1, num2)
                print(f"{num1} + {num2} = {result}")
            elif choice == '2':
                result = subtract(num1, num2)
                print(f"{num1} - {num2} = {result}")
            elif choice == '3':
                result = multiply(num1, num2)
                print(f"{num1} * {num2} = {result}")
            elif choice == '4':
                result = divide(num1, num2)
                print(f"{num1} / {num2} = {result}")
            
            input("\nPress Enter to continue...")
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
