## Calculator

print("--- Python Basic Calculator ---")
print("Select an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")    
print("5. Floor Division (//)")
print("6. Modulo (%)")
print("7. Exponentiation (**)")


choice = input("\nEnter operation symbol (+, -, *, /, //, %, **): ").strip()

# Take two numbers as input from the user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

if choice == '+':
    result = num1 + num2
    print(f"\nResult: {num1} + {num2} = {result}")

elif choice == '-':
    result = num1 - num2
    print(f"\nResult: {num1} - {num2} = {result}")

elif choice == '*':
    result = num1 * num2
    print(f"\nResult: {num1} * {num2} = {result}")

elif choice == '/':
    if num2 == 0:
        print("\nError: Division by zero is not allowed.")
    else:
        result = num1 / num2
        print(f"\nResult: {num1} / {num2} = {result}")

elif choice == '//':
    if num2 == 0:
        print("\nError: Floor division by zero is not allowed.")
    else:
        result = num1 // num2
        print(f"\nResult: {num1} // {num2} = {result}")

elif choice == '%':
    if num2 == 0:
        print("\nError: Modulo by zero is not allowed.")
    else:
        result = num1 % num2
        print(f"\nResult: {num1} % {num2} = {result}")

elif choice == '**':
    result = num1 ** num2
    print(f"\nResult: {num1} ** {num2} = {result}")

else:
    print("\nInvalid operation selected. Please run the program again and choose a valid operator.")