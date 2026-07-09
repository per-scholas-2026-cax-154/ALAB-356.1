"""
Task 1: Using Built-in Modules
1. Write a Python script (e.g., builtin_usage.py) that:
   - Imports the math, random, and platform modules.
   - Generates a random integer between 1 and 100 using the random module.
   - Calculates the square root of that number using math.sqrt and rounds it
     down (using math.floor or by converting to an integer).
   - Retrieves and prints the system’s OS name and Python version using
functions from the platform module.
2. Your program should print descriptive messages for each output (e.g.,
“Random Number:”, “Square Root (floored):”, “Operating System:”, “Python Version:”).
"""

import math, random, platform

rand_int = random.randint(1, 100)
sqrt_floored = math.floor(math.sqrt(rand_int))
os_name = platform.system()
python_version = platform.python_version()

print(f"Random Number: {rand_int}")
print(f"Square Root (floored): {sqrt_floored}")
print(f"Operating System: {os_name}")
print(f"Python Version: {python_version}")