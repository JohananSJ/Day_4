def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
print("================================")
print(" Welcome to the Calculator App ")
print("================================")
print("\nPlease choose an operation:")
print("1. Addition")
print("2. Subtraction")
choice = input("Enter your choice (1 or 2): ")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
if choice == "1":
    result = add(num1, num2)
    print("\nThe addition result is:", result)

elif choice == "2":
    result = subtract(num1, num2)
    print("\nThe subtraction result is:", result)

else:
    print("\nInvalid choice. Please run the program again and choose 1 or 2.")
print("\nThank you for using the Calculator App!!!")    