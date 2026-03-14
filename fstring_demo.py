"""
Educational demo: normal strings vs f-strings (PEP 498).
Compatible with Python 3.12+.
"""

# Normal string formatting with concatenation or format().
name = "Asha"
count = 3
price = 19.995

# Normal string (no interpolation happens).
normal = "Hello, {name}. You bought {count} items."
print("NORMAL STRING (no interpolation):")
print(normal)
print()

# Using str.format() for interpolation (older style).
format_string = "Hello, {name}. You bought {count} items."
print("FORMAT STRING (.format):")
print(format_string.format(name=name, count=count))
print()

# f-strings evaluate expressions at runtime.
print("F-STRING (evaluates expressions):")
print(f"Hello, {name}. You bought {count} items.")
print()

# f-strings can include expressions, not just variable names.
# Here we compute a total and format with 2 decimal places.
print("F-STRING (expressions and formatting):")
print(f"Total = {count * price:.2f}")
print()

# f-strings evaluate immediately to a normal str.
# The result is not a template object; it's a plain string.
result = f"{name.upper()} has {count + 1} items now."
print("F-STRING RESULT TYPE:")
print(type(result), "->", result)
