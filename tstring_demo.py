"""
Educational demo: template strings (t-strings) from PEP 750.
Requires Python 3.14+.
"""

# A t-string preserves the template structure instead of eagerly producing a str.
# This is useful for safe interpolation, internationalization, SQL building, etc.
name = "Asha"
count = 3
price = 19.995

print("T-STRING (template object, not a str):")

# t"..." produces a Template object that keeps strings and values separate.
# It does NOT immediately combine them into a final string.
template = t"Hello, {name}. You bought {count} items."
print(template)
print("Type:", type(template))
print()

# Compare to f-string: it eagerly evaluates into a str.
print("F-STRING (eager str):")
print(f"Hello, {name}. You bought {count} items.")
print("Type:", type(f"{name}"))
print()

# Expressions are captured as values (not formatted into text yet).
# Here we show that the expression result is stored in the template values.
expr_template = t"Total = {count * price}"
print("T-STRING WITH EXPRESSION:")
print(expr_template)
print("Type:", type(expr_template))
