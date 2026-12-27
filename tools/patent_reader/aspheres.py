"""A second way to read aspheric terms, for tables that ``tables.asph`` does not understand.

``read(text, labels)`` tries three layouts and returns the one that covers the most surfaces:

* blocks: ``Surface 4  K = -0.5  A4 = 7.1E-01``
* rows: ``No. K A4 A6`` and then one line for each surface
* columns: ``S1 S2``, and then ``K v v  A4 v v`` or ``K v K v  A4 v A4 v``

``marked(text, labels)`` finds the surfaces that the lens table marks as aspheric. A lens with a
marked surface and no terms for it is incomplete and must not be accepted.
"""

import re

from tables import ORD, norm, words

NUMBER = r"[-+]?(?:\d+\.?\d*|\.\d+)(?:E[-+]?\d+)?"
MARKS = [
    r"(?<![\w.,])(\d{1,2})\s*\*+(?=\s)",
    r"(?<![\w.,])\*+\s?(\d{1,2})(?=\s)",
    r"(?i)(?<![\w.,])(\d{1,2})\s*\(\s*asp\w*\.?\s*\)",
    r"(?<![\w.,])(\d{1,2})\s+ASP\b",
]
START = re.compile(  # where the aspheric terms begin in a table that also has the surfaces
    r"aspher\w* (?:surface )?(?:data|coef|const)|\b(?:Si|No\.|Numbers?|KA?|\.kappa\.)\s+(?:KA?|\.kappa\.|RB3|A3|A4)\b",
    re.I,
)
CONIC = re.compile(r"^(K|k|κ|KA|cc|CC|K\(Conic\)|Conic|conic)$")
TERM = re.compile(r"^(?:[AaBCcDEGHα]|AD|AE|AR|A_|RA|RB|Am|a_)\(?(\d{1,2})\)?$")
NAMED = re.compile(r"^[A-J]\((\d{1,2})th\)$")


def split(table):
    """The part with the surfaces and the part with the aspheric terms."""
    match = START.search(table)
    return (table[: match.start()], table[match.start() :]) if match else (table, "")


def of_example(table, text):
    """Tables further down that have the aspheric terms of the same example."""
    match = re.search(r"(?i)\b(example|embodiment)[ -]?(\d+)\b", table[:200])
    if not match:
        return ""
    title = rf"(?i)TABLE-US-\d+\s+TABLE \d+\s+{match[1]}[ -]?{match[2]}\b[^\d]{{0,20}}aspher"
    return " ".join(x for x in re.findall(r"TABLE-US-\d+[^\n]*", text) if re.match(title, x))


def marked(text, labels):
    found = {int(n) for pattern in MARKS for n in re.findall(pattern, text)}
    return found & labels


def name(token):
    token = token.rstrip(":=")
    if CONIC.match(token):
        return "KA" if token == "KA" else "k"
    match = TERM.match(token) or NAMED.match(token)
    if match and 2 <= int(match[1]) <= 30:
        return int(match[1])
    return token if re.match(r"^[A-J]$", token) else None


def value(token):
    if token in ("—", "-", "–"):
        return 0.0
    return float(token) if re.fullmatch(NUMBER, token) else None


def tokens(text):
    text = words(text)
    text = re.sub(
        r"(?i)\b(" + "|".join(ORD[:9]) + r") (?=surface)", lambda m: f"{ORD.index(m[1].lower()) + 1}th ", text
    )
    text = norm(text.replace(".kappa.", " κ "))
    text = re.sub(r"(\d\.\d+)\.E", r"\1E", text)
    text = re.sub(r"(?<= )([-+]?\d) \.(\d{4,})", r"\1.\2", text)
    text = re.sub(r"\b([A-J])\s?\(\s?(\d+)th\)", r"\1(\2th)", text)
    text = re.sub(r"\b([ACB]) (\d{1,2})\s*=", r"\1\2 =", text)
    text = re.sub(r"[\[\],;]", " ", text)
    # every way to name a surface becomes @number
    text = re.sub(r"(?i)\b(\d{1,2})\s?(?:st|nd|rd|th)[- ]?surface\b:?", r" @\1 ", text)
    text = re.sub(r"(?i)\bsurface(?: number| no\.?| #)?\s*[:=]?\s*(\d{1,2})(?= )(?! \d)", r" @\1 ", text)
    text = re.sub(r"(?<![\w.])[SR]i?(\d{1,2})\*?(?= )", r" @\1 ", text)
    text = re.sub(r"\s*=\s*", " = ", text)
    return text.split()


def surface(token, labels, bare=True):
    if token.startswith("@"):
        token = token[1:]
    elif not bare:
        return None
    token = token.strip("*")
    return int(token) if token.isdigit() and int(token) in labels else None


def blocks(tk, labels):
    found, current = {}, None
    for i, token in enumerate(tk):
        if token.startswith("@"):
            current = surface(token, labels)
        elif token == "=" and current is not None and i + 1 < len(tk):
            key, number = name(tk[i - 1]), value(tk[i + 1])
            if key is not None and number is not None:
                found.setdefault(current, {}).setdefault(key, number)
    return found


def rows(tk, labels):
    found, header, last, i = {}, [], None, 0
    while i < len(tk):
        j = i
        while j < len(tk) and (name(tk[j]) is not None or tk[j] in ("R", "r")):
            j += 1
        if j - i >= 2:
            header = [name(x) for x in tk[i:j]]
            i = j
            line = last if value(tk[j] if j < len(tk) else "") is not None and last is not None else None
            if line is None or surface(tk[j], labels) is not None and "." not in tk[j]:
                last = None
                continue
        else:
            line = surface(tk[i], labels)
            if tk[i].startswith("@"):
                last = line
            i += 1
        if line is None or not header:
            continue
        numbers = []
        while i < len(tk) and len(numbers) < len(header) and value(tk[i]) is not None:
            numbers.append(value(tk[i]))
            i += 1
        if len(numbers) >= min(2, len(header)):
            for key, number in zip(header, numbers):
                if key is not None:
                    found.setdefault(line, {}).setdefault(key, number)
        elif numbers:
            i -= len(numbers)
    return found


def columns(tk, labels, short=None):
    """``short`` collects lines with blank cells: (surfaces, term, numbers)."""
    found, heads, seen, i = {}, [], {}, 0
    while i < len(tk):
        key = name(tk[i])
        if key is None:
            j = i
            while j < len(tk) and surface(tk[j], labels) is not None:
                j += 1
            strong = tk[i].startswith("@")
            if j - i >= 2 or strong:
                heads, seen = [surface(x, labels) for x in tk[i:j]], {}
            i = max(j, i + 1)
            # "Coefficient: S2" behind the first label
            if strong and i + 1 < len(tk) and tk[i].lower().startswith(("coefficient", "aspher")):
                while i < len(tk) and name(tk[i]) is None:
                    if tk[i].startswith("@") and surface(tk[i], labels) is not None:
                        heads.append(surface(tk[i], labels))
                    i += 1
            continue
        i += 1
        numbers = []
        while i < len(tk) and len(numbers) < len(heads) and value(tk[i]) is not None:
            numbers.append(value(tk[i]))
            i += 1
        if len(numbers) == len(heads):
            for head, number in zip(heads, numbers):
                found.setdefault(head, {}).setdefault(key, number)
        elif len(numbers) == 1 and seen.get(key, 0) < len(heads):
            found.setdefault(heads[seen.get(key, 0)], {}).setdefault(key, numbers[0])
            seen[key] = seen.get(key, 0) + 1
        elif numbers and isinstance(key, int) and short is not None:
            short.append((tuple(heads), key, numbers))
    return found


def terms(found):
    """Surfaces with at least one aspheric term or a conic."""
    return {n for n, e in found.items() if any(v for v in e.values())}


def read(text, labels):
    """The terms of each surface, and the lines with blank cells."""
    tk = tokens(text)
    short = []
    readings = [(blocks(tk, labels), []), (rows(tk, labels), []), (columns(tk, labels, short), short)]
    return max(readings, key=lambda r: (len(terms(r[0])), sum(len(e) for e in r[0].values())))
