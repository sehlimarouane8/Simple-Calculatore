def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b if b != 0 else "Cannot divide by zero"

print("Select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

choice = input("Enter choice (1/2/3/4): ")
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if choice == '1':
    print(add(a, b))
elif choice == '2':
    print(subtract(a, b))
elif choice == '3':
    print(multiply(a, b))
elif choice == '4':
    print(divide(a, b))
else:
    print("Invalid input")
