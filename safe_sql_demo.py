"""
Educational demo: using t-strings (PEP 750) to build SQL safely.
Requires Python 3.14+.

The key idea: a t-string keeps literal SQL text and user-supplied values
separate (template.strings vs template.values). We walk the template and
turn it into a parameterized query + a tuple of bind parameters, instead of
pasting user input directly into the SQL text. This avoids SQL injection
even though the t-string "looks like" plain string interpolation.
"""

from string.templatelib import Template


def build_parameterized_query(template: Template) -> tuple[str, tuple]:
    """Convert a t-string Template into a '?'-style parameterized query."""
    sql_parts = []
    params = []
    for part in template:
        if isinstance(part, str):
            sql_parts.append(part)
        else:
            sql_parts.append("?")
            params.append(part.value)
    return "".join(sql_parts), tuple(params)


# A malicious value an attacker might try to sneak in via user input.
user_supplied_name = "Asha'; DROP TABLE users; --"
min_age = 21

# This LOOKS like an f-string but is a t-string: nothing is executed yet,
# the raw pieces and values are preserved.
query = t"SELECT * FROM users WHERE name = {user_supplied_name} AND age >= {min_age}"

print("UNSAFE EQUIVALENT (what an f-string would eagerly produce):")
print(f"SELECT * FROM users WHERE name = {user_supplied_name} AND age >= {min_age}")
print("^ Notice the attacker's SQL fragment lands directly in the query text.")
print()

sql, params = build_parameterized_query(query)
print("SAFE T-STRING RESULT:")
print("Query :", sql)
print("Params:", params)
print()
print("STRUCTURE NOTE:")
print("The malicious value never touches the SQL text; it travels as a bind")
print("parameter, exactly how sqlite3/psycopg2/etc. expect untrusted input.")
