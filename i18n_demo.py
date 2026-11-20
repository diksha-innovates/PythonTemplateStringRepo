"""
Educational demo: using t-strings (PEP 750) for localization (i18n).
Requires Python 3.14+.

The key idea: template.strings gives us the literal text segments of a
message, which we can use as a lookup key independent of the actual
runtime values. That lets us swap in a translated phrase while still
substituting the caller's original values, instead of re-writing format
calls per language.
"""

from string.templatelib import Template

# A tiny "translation table" keyed by the literal (untranslated) text
# segments of a message, joined with a placeholder marker.
TRANSLATIONS = {
    "Hello, {}! You have {} new messages.": {
        "en": "Hello, {}! You have {} new messages.",
        "fr": "Bonjour, {} ! Vous avez {} nouveaux messages.",
        "hi": "Namaste, {}! Aapke paas {} naye sandesh hain.",
    }
}


def translate(template: Template, lang: str) -> str:
    """Look up the translated phrase for a template's literal text, then
    substitute in the template's runtime values."""
    strings = [s for s in template.strings]
    values = [v for v in template.values]

    key = "{}".join(strings)
    phrase_table = TRANSLATIONS[key]
    translated_key = phrase_table.get(lang, phrase_table["en"])

    return translated_key.format(*values)


name = "Asha"
unread_count = 3

message = t"Hello, {name}! You have {unread_count} new messages."

print("TEMPLATE (language-independent structure):")
print("Literal segments:", message.strings)
print("Values          :", message.values)
print()

for lang in ("en", "fr", "hi"):
    print(f"[{lang}]", translate(message, lang))

print()
print("STRUCTURE NOTE:")
print("Because the literal text and the values are kept separate, the same")
print("Template object can be rendered in any language without re-running")
print("the original f-string/format call for each locale.")
