def greet(name):
    print("Hello", name)
user_name = input("Enter your name: ") 
greet(user_name)

def square(number):
    return number * number
number = int(input("Enter a number to find its square: "))
result = square(number)
print("The square of", number, "is:", result)
