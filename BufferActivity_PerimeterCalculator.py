# ----------------------------------------------------
# Buffer Activity
# Perimeter Calculator using Functions
# ----------------------------------------------------

# Square Perimeter
def square_perimeter(side):

    return 4 * side


# Rectangle Perimeter
def rectangle_perimeter(length, width):

    return 2 * (length + width)


side = float(input("Enter side of square: "))
print("Square Perimeter =", square_perimeter(side))

print()

length = float(input("Enter rectangle length: "))
width = float(input("Enter rectangle width: "))

print("Rectangle Perimeter =", rectangle_perimeter(length, width))