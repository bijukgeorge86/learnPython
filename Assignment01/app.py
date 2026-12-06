# Accept two inputs from the user as strings first
str_num1 = input("Enter the first number: ")
str_num2 = input("Enter the second number: ")

# Convert the string inputs to floats for numeric operations
num1 = float(str_num1)
num2 = float(str_num2)

# Perform numeric operations
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2

# Perform string concatenation
concatenation = str_num1 + str_num2

# Display the results
print("\n--- Results ---")
print(f"Addition ({num1} + {num2}): {addition}")
print(f"Subtraction ({num1} - {num2}): {subtraction}")
print(f"Multiplication ({num1} * {num2}): {multiplication}")

# Handle division by zero safely
if num2 != 0:
    division = num1 / num2
    print(f"Division ({num1} / {num2}): {division}")
else:
    print("Division: Cannot divide by zero.")

print(f"String Concatenation: {concatenation}")