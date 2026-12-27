"""Find the name that a patent gives to an example, such as "Numerical Example 17"."""

# ruff: noqa: E501, E741

import re

ORDINALS = (
    "first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth "
    "thirteenth fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth twentieth"
).split()
KIND = r"(?:example|embodiment|working example|numerical (?:value )?data)"
HEADING = re.compile(
    rf"\b(?:(?P<word>{'|'.join(ORDINALS)}|\d{{1,2}} ?\^?(?:st|nd|rd|th)) (?P<kind1>(?:numerical |practical )?{KIND})"
    rf"|(?P<kind2>(?:numerical |practical )?{KIND})s? ?"
    r"(?:no\.? ?)?(?P<number>\d{1,2}(?:-\d{1,2})?)(?![\d.]))",
    re.I,
)


def candidate(text: str, table: int, inside_only: bool) -> tuple[str, tuple] | None:
    """The heading in the first words of a table, or else the last one before it."""
    label = re.search(rf"TABLE-US-0*{table}\b", text)
    if not label:
        return None
    match = HEADING.search(text[label.end() : label.end() + 150])
    if not match and not inside_only:
        previous = text[max(0, label.start() - 1500) : label.start()]
        previous = previous[previous.rfind("TABLE-US-") + 1 :]
        match = ([None] + list(HEADING.finditer(previous)))[-1]
    if not match:
        return None
    kind = (match["kind1"] or match["kind2"]).title()
    if match["word"]:
        word = match["word"].lower()
        digits = re.match(r"\d+", word)
        number = digits.group() if digits else str(ORDINALS.index(word) + 1)
    else:
        number = match["number"]
    return f"{kind} {number}", tuple(int(n) for n in number.split("-"))


def examples(text: str, tables: list[int]) -> list[str | None]:
    """The heading of each table, or None. The numbers have to rise from one lens to the
    next. If they don't, the headings before the tables are left out, and if that does
    not help, none can be trusted."""
    text = re.sub(r"\s+", " ", text)
    for inside_only in (False, True):
        found = [candidate(text, table, inside_only) for table in tables]
        numbers = [f[1] for f in found if f]
        if all(b > a for a, b in zip(numbers, numbers[1:])):
            return [f and f[0] for f in found]
    return [None] * len(tables)
