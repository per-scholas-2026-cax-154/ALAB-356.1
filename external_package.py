"""
Task 3: Using PIP and an External Package
1. Choose a third-party package (for example, colorama or requests).
2. Using PIP, install the selected package.
3. Write a script (e.g., external_package.py) that:
   - Imports the package.
   - Demonstrates a simple usage of the package. For instance, if using colorama,
   print a colored text message; if using requests, fetch a URL and print the HTTP status code.
4. Include a comment at the top of your script explaining that the package
must be installed (e.g., # Requires colorama; install with: pip install colorama).
"""

import colorama     # Requires colorama; install with: pip install colorama

colorama.init()
for name, value in colorama.Fore.__dict__.items():
    # skip private attrs and non-string values
    if name.startswith('_'):
        continue
    if not isinstance(value, str):
        continue
    # print the attribute name in its color
    print(getattr(colorama.Fore, name) + name + colorama.Style.RESET_ALL)
