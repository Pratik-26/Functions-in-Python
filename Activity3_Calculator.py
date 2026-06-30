# ----------------------------------------------------
# Activity 3 : Calculator using Functions
# ----------------------------------------------------

# Function to Add
def add(a, b):
    return a + b


# Function to Subtract
def subtract(a, b):
    return a - b


# Function to Multiply
def multiply(a, b):
    return a * b


# Function to Divide
def divide(a, b):
    return a / b


# Menu
print("Calculator")
print("a. Add")
print("b. Subtract")
print("c. Multiply")
print("d. Divide")

choice = input("Enter your choice (a/b/c/d): ")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if choice == "a":

    print("Answer =", add(num1, num2))

elif choice == "b":

    print("Answer =", subtract(num1, num2))

elif choice == "c":

    print("Answer =", multiply(num1, num2))

elif choice == "d":

    print("Answer =", divide(num1, num2))

else:

    print("Invalid Choice!")