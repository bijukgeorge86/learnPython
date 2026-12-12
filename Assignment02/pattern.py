#Pattern

print("--- Numeric Pattern Generator ---")

rows = int(input("Enter the number of rows: "))

# Validate that the input is a positive integer
if rows <= 0:
    print("Please enter a positive number greater than 0.")
else:
    print() 
    
    for i in range(1, rows + 1):
        
        for j in range(i, 0, -1):
            print(j, end=" ")
            
        print()