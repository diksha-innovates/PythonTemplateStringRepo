"""
Demonstrate the structure of a Template object (PEP 750).
Requires Python 3.14+.
"""

# The Template object preserves structure: static strings and dynamic values.
name = "Asha"
count = 3
price = 19.995

# Build a t-string with literal text and expressions.
tmpl = t"Hello, {name}! Total = {count * price}"

print("TEMPLATE OBJECT:")
print(tmpl)
print("Type:", type(tmpl))
print()

# The template stores literal text segments separately from values.
print("template.strings (literal pieces):")
print(tmpl.strings)
print()

print("template.values (evaluated values):")
print(tmpl.values)
print()

# Note: the structure is preserved. You can safely process strings and values
# separately (e.g., for escaping, localization, or custom rendering).
print("STRUCTURE NOTE:")
print("The template keeps static text in 'strings' and dynamic parts in 'values'.")
