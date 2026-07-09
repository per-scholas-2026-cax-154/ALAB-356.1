"""
Task 2: Creating and Importing a Custom Module
1. Create a new Python file named utilities.py that defines at least the following functions:
   - greet(name): Returns a greeting string for the given name.
   - factorial(n): Returns the factorial of n (you may use functions from the math module if needed).
2. Organize utilities.py into a package:
   - Create a folder named mypackage and move utilities.py inside it.
   - Include an empty __init__.py file in the mypackage folder.
3. Write another script (e.g., use_utilities.py) that:
   - Imports your custom module using the package name (e.g., from mypackage import utilities).
   - Calls both greet and factorial functions and prints their outputs.
"""

from mypackage import utilities
import random

greeting = utilities.greet("Alice")
num = random.randint(1, 10)
fact = utilities.factorial(num)

print(greeting)
print(f"Factorial of {num}: {fact}")