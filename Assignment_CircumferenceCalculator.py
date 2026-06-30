# ----------------------------------------------------
# Assignment
# Circumference of a Circle
# ----------------------------------------------------

import math


# Function
def circumference(radius):

    return 2 * math.pi * radius


radius = float(input("Enter the radius: "))

print()

print("Circumference =", circumference(radius))