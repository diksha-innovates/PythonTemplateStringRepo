"""
Educational demo: using t-strings (PEP 750) to render HTML safely.
Requires Python 3.14+.

The key idea: literal HTML markup (template.strings) was written by the
developer and is trusted, while interpolated values (template.values) came
from a variable and may be untrusted. We escape only the values, never the
literal markup, and reassemble the page. This is exactly how real
templating engines (Django, Jinja2) avoid cross-site scripting (XSS).
"""

from html import escape
from string.templatelib import Template


def render_html(template: Template) -> str:
    """Render a t-string Template to a str, escaping only interpolated values."""
    rendered = []
    for part in template:
        if isinstance(part, str):
            rendered.append(part)  # trusted literal markup, left as-is
        else:
            rendered.append(escape(str(part.value)))  # untrusted value, escaped
    return "".join(rendered)


username = "Asha"
# An attacker-controlled comment trying to inject a <script> tag.
comment = "<script>alert('xss')</script>"

page = t"<p>Welcome, {username}!</p><p>Comment: {comment}</p>"

print("UNSAFE EQUIVALENT (what an f-string would eagerly produce):")
print(f"<p>Welcome, {username}!</p><p>Comment: {comment}</p>")
print("^ The <script> tag would execute if sent to a browser as-is.")
print()

print("SAFE T-STRING RESULT (values escaped, markup untouched):")
print(render_html(page))
print()
print("STRUCTURE NOTE:")
print("template.strings (trusted markup) is emitted verbatim; only")
print("template.values (untrusted data) is passed through html.escape().")
