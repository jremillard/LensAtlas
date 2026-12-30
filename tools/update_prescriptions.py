"""Counts the surface formulas of all lenses and writes the counts into PRESCRIPTIONS.md.

    python tools/check_format.py              # first, because it writes catalog/designs.csv
    python tools/update_prescriptions.py

Reads the tables in the section Prescription of every lens.md. Writes catalog/prescriptions.csv with one
line per lens, the charts catalog/prescriptions-*.svg, and the text between the ``<!-- name -->`` and
``<!-- end of name -->`` marks of PRESCRIPTIONS.md. Run it again whenever lenses were added.

A table column or a kind of surface that it doesn't know stops it, so that a new form is not left out of
the counts without anyone noticing.
"""

import csv
import re
import statistics
from collections import Counter, defaultdict

from atlas import DESIGNS, ROOT, section, tables

CATALOG = ROOT / "catalog"

# Powers that some sources call by letters. The conventions of these lens.md files say so.
LETTERS = {"A": 4, "B": 6, "C": 8, "D": 10, "AD": 4, "AE": 6}

# The words of the "surfaces" line in lens.md. None: the tables of terms say more than the word.
WORDS = {
    "sphere": None, "plane": None, "tilted plane": None, "conic": None, "even asphere": None,
    "odd asphere": None, "Forbes asphere": None, "Qcon asphere": None, "Forbes Qcon": None, "Forbes Qbfs": None,
    "freeform XY polynomial": None, "XY polynomial": None, "freeform Zernike": None, "Zernike": None,
    "mirror": None, "tilted and decentered": None, "curved image": None,
    "ideal lens": "ideal lens",
    "diffractive": "diffractive",
    "Fresnel": "Fresnel",
    "grating": "grating",
    "toroidal grating": "grating",
    "cylinder": "cylinder or toroid",
    "toroid or cylinder": "cylinder or toroid",
    "toroid": "cylinder or toroid",
    "biconic": "biconic",
    "anamorphic asphere": "anamorphic asphere",
    "toroid with asphere": "cylinder or toroid",
    "biconic with XY polynomial": "biconic",
    "asphere": None,
    "off-axis conic with XY polynomial": "off-axis conic",
    "twisted toroid": "twisted toroid",
    "cubic spline": "cubic spline",
    "superconic": "superconic",
    "gradient index": "gradient index",
    "tilted": None, "decentered": None,
}  # fmt: skip

# From the most to the least unusual. A lens counts in the first group that one of its forms is in.
GROUPS = [
    ("freeform", ["XY polynomial", "Zernike", "biconic", "off-axis conic", "twisted toroid"]),
    ("Forbes Q", ["Forbes Qcon", "Forbes Qbfs"]),
    ("other", ["cubic spline", "superconic", "anamorphic asphere", "cylinder or toroid", "diffractive", "grating", "gradient index", "ideal lens"]),
    ("odd asphere", ["odd asphere"]),
    ("even asphere", ["even asphere"]),
    ("conic only", ["conic"]),
    ("spheres only", ["sphere"]),
]

FORMS = [
    ("sphere", "Spheres and planes, nothing else"),
    ("conic", "Conic constant, on any surface"),
    ("even asphere", "Even powers of r"),
    ("odd asphere", "Odd powers of r"),
    ("Forbes Qcon", "Forbes Qcon"),
    ("Forbes Qbfs", "Forbes Qbfs"),
    ("XY polynomial", "XY polynomial"),
    ("Zernike", "Zernike polynomials"),
    ("biconic", "Biconic, two radii in one square root"),
    ("off-axis conic", "Off-axis conic, with its origin at the used part"),
    ("twisted toroid", "Toroid whose cross curve changes and twists along the main curve"),
    ("cubic spline", "Cubic spline, given point by point"),
    ("superconic", "Superconic"),
    ("anamorphic asphere", "Anamorphic asphere, two radii and aspheric terms"),
    ("cylinder or toroid", "Cylinder or toroid"),
    ("diffractive", "Diffractive surface"),
    ("grating", "Grating"),
    ("gradient index", "Gradient index"),
    ("ideal lens", "Ideal lens (stands for unknown optics)"),
]

ORDERS = [("up to r^8", 8), ("r^10", 10), ("r^12, r^14", 14), ("r^16", 16), ("r^18, r^20", 20), ("above r^20", 999)]

PERIODS = [(0, 1969, "before 1970"), (1970, 1979, "1970 to 1979"), (1980, 1989, "1980 to 1989")]
PERIODS += [(y, y + 4, f"{y} to {y + 4}") for y in range(1990, 2101, 5)]


def number(text):
    try:
        return float(text)
    except ValueError:
        return 0.0


def term(name):
    """What a column or row of a table of terms means: a form and its power, or None for other data."""
    name = name.strip()
    if name in ("K", "k", "CC"):
        return "conic", 2
    if match := re.fullmatch(r"A(\d+)", name):
        power = int(match[1])
        return ("odd asphere" if power % 2 else "even asphere"), power
    if name in LETTERS:
        return "even asphere", LETTERS[name]
    if match := re.fullmatch(r"Q(\d+)", name):
        return "Forbes Qcon", 2 * int(match[1]) + 4
    if match := re.fullmatch(r"Qbfs(\d+)", name):
        return "Forbes Qbfs", 2 * int(match[1]) + 4
    if match := re.fullmatch(r"[xX]\^?(\d+)(?: ?[yY]\^?(\d+))?|[yY]\^?(\d+)", name):
        return "XY polynomial", sum(int(g) for g in match.groups() if g)
    if match := re.fullmatch(r"Z(\d+)", name):
        return "Zernike", None
    if name in ("Kx", "Ky", "Ke"):
        return "conic", 2
    if name in ("AR", "BR", "CR", "DR"):
        return "anamorphic asphere", 4 + 2 * "ABCD".index(name[0])
    if re.fullmatch(r"a\d+|[A-D]P|[BD]\d+[se]?|A\d+e|r_norm|order|surface|term|a|b|t \(deg\)|.* (decenter|rotation) \(.*\)", name):
        return None
    if match := re.fullmatch(r"[XY]A(O?)([D-G])", name):
        return "twisted toroid", 4 + 2 * "DEFG".index(match[2]) - (1 if match[1] else 0)
    if re.fullmatch(r"BO?[C-G]|Q[C-E]|main curve|AS\d+", name):
        return None
    raise ValueError(f"unknown term {name!r}")


def surface_terms(body, where):
    """For each surface, the terms that are not zero: {surface: [(form, power, value), ...]}."""
    found = defaultdict(list)
    for table in tables(body):
        columns = list(table[0]) if table else []
        first = columns[0] if columns else ""
        try:
            if first == "term":
                for row in table:
                    for column in columns[1:]:
                        if (meaning := term(row["term"])) and (value := number(row[column])):
                            found[column.removeprefix("surface ")].append((*meaning, value))
            elif first.startswith("surface") and "thickness" not in columns and not any("um" in c for c in columns):
                if any(re.fullmatch(r"C\d", c) for c in columns):
                    continue  # the phase of a diffractive surface, not a height
                for row in table:
                    for column in columns[1:]:
                        if column == "radius":
                            continue
                        if (meaning := term(column)) and (value := number(row.get(column, ""))):
                            found[row[first]].append((*meaning, value))
        except ValueError as error:
            raise SystemExit(f"{where}: {error}. Teach term() what it is.") from None
    return found


def read(lens):
    """The forms of one lens, from its line in designs.csv and its tables."""
    text = (DESIGNS / lens["path"] / "lens.md").read_text(encoding="utf-8")
    surfaces = surface_terms(section(text, "Prescription") or "", lens["path"])
    forms = {form for terms in surfaces.values() for form, _, _ in terms}
    for word in lens["surfaces"].split(","):
        if word.strip() not in WORDS:
            raise SystemExit(f"{lens['path']}: unknown kind of surface {word.strip()!r}. Add it to WORDS.")
        if WORDS[word.strip()]:
            forms.add(WORDS[word.strip()])
    if "gradient" in lens["materials"]:
        forms.add("gradient index")
    curved = [terms for terms in surfaces.values() if any(form != "conic" for form, _, _ in terms)]
    powers = [power for terms in curved for form, power, _ in terms if form != "conic" and power]
    conics = [value for terms in surfaces.values() for form, _, value in terms if form == "conic"]
    return {
        "lens": lens["path"],
        "published": lens["published"],
        "group": next((n for n, members in GROUPS if forms & set(members)), "spheres only"),
        "forms": ", ".join(name for name, _ in FORMS if name in forms) or "sphere",
        "aspheric_surfaces": len(surfaces),
        "highest_power": max(powers, default=""),
        "most_terms": max((sum(f != "conic" for f, _, _ in terms) for terms in curved), default=""),
        "powers": " ".join(map(str, sorted(set(powers)))),
        "largest_conic": f"{max(conics, key=abs):g}" if conics else "",
    }


# --- Tables ----------------------------------------------------------------------------------


def period(row):
    year = int(row["published"][:4])
    return next(name for low, high, name in PERIODS if low <= year <= high)


def table(head, rows):
    """A Markdown table, first column left, the others right."""
    lines = ["| " + " | ".join(head) + " |", "|---|" + "---:|" * (len(head) - 1)]
    return lines + ["| " + " | ".join(f"{c:,}" if isinstance(c, int) else str(c) for c in r) + " |" for r in rows]


def powers(row):
    return {int(p) for p in row["powers"].split()}


def order_group(row):
    return next(name for name, limit in ORDERS if row["highest_power"] <= limit)


def nice(text):
    return re.sub(r"\^(\d+)", r"<sup>\1</sup>", text)


def link(row):
    source, lens = row["lens"].split("/")[-2:]
    return f"[{source} {lens}](designs/{row['lens']}/lens.md)"


def percent(part, whole):
    share = 100 * part / whole if whole else 0
    return "0%" if not part else "under 1%" if share < 1 else f"{share:.0f}%"


def forms_table(rows):
    lines = []
    for form, title in FORMS:
        group = [r for r in rows if form in r["forms"].split(", ")]
        if group:
            years = sorted(r["published"][:4] for r in group if "/LensLibrary/" not in r["lens"])
            span = "" if not years else years[0] if years[0] == years[-1] else f"{years[0]} to {years[-1]}"
            sources = len({r["lens"].rsplit("/", 1)[0] if not r["lens"].startswith("coll") else r["lens"] for r in group})
            lines.append([title, len(group), percent(len(group), len(rows)), sources, span])
    simple = {"sphere", "conic", "even asphere", "odd asphere"}
    count = sum(set(r["forms"].split(", ")) <= simple for r in rows)
    return [
        *table(["form", "lenses", "share", "sources", "published"], lines),
        "",
        f"A lens counts in every form it has, so the shares add up to more than 100%. {count:,} of {len(rows):,} lenses "
        "need nothing but spheres, conics, even powers and odd powers.",
    ]


def by_period(patents, key, names):
    counts = defaultdict(Counter)
    for row in patents:
        counts[period(row)][key(row)] += 1
    return [(name, [counts[name][n] for n in names]) for _, _, name in PERIODS if name in counts]


def kinds_section(patents):
    names = [name for name, _ in reversed(GROUPS)]
    rows = by_period(patents, lambda r: r["group"], names)
    chart("kinds", "Kind of prescription, share of the patent lenses of each period", names, rows, KIND_COLORS)
    return [
        "![Share of each kind by period](catalog/prescriptions-kinds.svg)",
        "",
        *table(["published", *names, "lenses"], [[name, *counts, sum(counts)] for name, counts in rows]),
    ]


def orders_section(patents):
    rows = [r for r in patents if r["highest_power"] != ""]
    names = [name for name, _ in ORDERS]
    counts = by_period(rows, order_group, names)
    chart("orders", "Highest power in the lens, share of the aspheric patent lenses of each period", names, counts, ORDER_COLORS)
    groups = defaultdict(list)
    for row in rows:
        groups[period(row)].append(row)
    lines = []
    for name, values in counts:
        group = groups[name]
        top = max(group, key=lambda r: r["highest_power"])
        median = statistics.median_low(r["highest_power"] for r in group)
        surfaces = statistics.median_low(r["aspheric_surfaces"] for r in group)
        lines.append([name, *values, nice(f"r^{median}"), nice(f"r^{top['highest_power']}"), surfaces])
    return [
        "![Highest power by period](catalog/prescriptions-orders.svg)",
        "",
        *table(["published", *map(nice, names), "middle lens", "highest", "aspheric surfaces, middle lens"], lines),
    ]


USES = [
    ("miniature camera lens", ["miniature camera lens"]),
    ("zoom lens", ["zoom lens"]),
    ("wide-angle and fisheye", ["wide-angle lens", "fisheye lens", "fisheye zoom lens"]),
    ("camera lens, normal field", ["camera lens", "lens with several focus positions"]),
]


def uses_section(patents, types):
    names = [name for _, _, name in PERIODS if any(period(r) == name for r in patents if r["highest_power"] != "")]
    lines = []
    for use, members in USES:
        cells = []
        for name in names:
            group = [r["highest_power"] for r in patents if types[r["lens"]] in members and period(r) == name
                     and r["highest_power"] != ""]  # fmt: skip
            cells.append(nice(f"r^{statistics.median_low(group)}") if len(group) >= 10 else "")
        lines.append([use, *cells])
    keep = [i for i in range(len(names)) if any(line[i + 1] for line in lines)]
    return table(["middle lens", *(names[i] for i in keep)], [[r[0], *(r[i + 1] for i in keep)] for r in lines])


def company(owner):
    owner = re.sub(r"[.,]", " ", owner).lower()
    merged = [("fuji", "Fujifilm and Fujinon"), ("largan", "Largan"), ("samsung", "Samsung"), ("canon", "Canon"),
              ("nikon", "Nikon"), ("olympus", "Olympus"), ("om digital", "Olympus"), ("sony", "Sony"), ("aac ", "AAC and Raytech"),
              ("raytech", "AAC and Raytech"), ("genius", "Genius"), ("sunny", "Sunny"), ("tamron", "Tamron"),
              ("panasonic", "Panasonic"), ("konica", "Konica Minolta"), ("minolta", "Konica Minolta"), ("ricoh", "Ricoh"),
              ("hoya", "Hoya and Pentax"), ("pentax", "Hoya and Pentax"), ("zeiss", "Zeiss"), ("kantatsu", "Kantatsu"),
              ("ofilm", "OFilm"), ("o-film", "OFilm"), ("o film", "OFilm")]  # fmt: skip
    return next((name for word, name in merged if word in f"{owner} "), "others")


def owners_section(patents, owners):
    groups = defaultdict(list)
    for row in patents:
        if row["highest_power"] != "":
            groups[company(owners[row["lens"]])].append(row)
    order = sorted(groups, key=lambda n: (n == "others", -len(groups[n])))
    lines = []
    for name in order:
        group = groups[name]
        if name != "others" and len(group) < 100:
            groups["others"] += group
            continue
        powers = [r["highest_power"] for r in group]
        odd = sum("odd asphere" in r["forms"] for r in group)
        conic = sum("conic" in r["forms"].split(", ") for r in group)
        lines.append([name, len(group), nice(f"r^{statistics.median_low(powers)}"), sum(p > 20 for p in powers), odd,
                      percent(conic, len(group))])  # fmt: skip
    return table(["owner", "aspheric lenses", "middle lens", nice("above r^20"), "odd powers", "use a conic constant"], lines)


def rare_section(rows):
    """Every source with an unusual form, for people who look for test cases."""
    lines = []
    for form, title in FORMS:
        if form in ("sphere", "conic", "even asphere", "odd asphere"):
            continue
        groups = defaultdict(list)
        for row in rows:
            if form in row["forms"].split(", "):
                groups[row["lens"].rsplit("/", 1)[0]].append(row)
        cells = []
        for source, group in sorted(groups.items(), key=lambda g: g[1][0]["published"]):
            if source.startswith("collections"):
                cells += [f"[{r['lens'].split('/')[-1]}](designs/{r['lens']}/lens.md)" for r in group]
            else:
                count = f" ({len(group)} lenses)" if len(group) > 1 else ""
                cells.append(f"[{source.split('/')[-1]}](designs/{source}/source.md){count}")
        if cells:
            lines.append([title, ", ".join(cells)])
    return ["| form | where |", "|---|---|", *(f"| {a} | {b} |" for a, b in lines)]


def extremes_section(rows):
    asphere = [r for r in rows if r["highest_power"] != ""]
    simple = [r for r in asphere if r["group"] in ("even asphere", "odd asphere")]
    odd = [r for r in simple if r["group"] == "odd asphere"]
    round_ones = [r for r in rows if r["group"] in ("even asphere", "odd asphere", "conic only")]
    traps = [
        ("An r^3 term", [r for r in round_ones if 3 in powers(r)]),
        ("An r^2 term, which changes the focal length", [r for r in round_ones if 2 in powers(r)]),
        ("An r^1 term, a point in the middle", [r for r in round_ones if 1 in powers(r)]),
        ("Even powers above r^16, the last one of Zemax's Even Asphere",
         [r for r in round_ones if r["group"] == "even asphere" and r["highest_power"] > 16]),
        ("Odd powers, and some above r^8, the last one of Zemax's Odd Asphere",
         [r for r in round_ones if r["group"] == "odd asphere" and r["highest_power"] > 8]),
        ("A conic constant above 50 or below -50",
         [r for r in round_ones if abs(number(r["largest_conic"])) > 50]),
        ("Aspheric terms, but no conic constant other than 0", [r for r in asphere if not r["largest_conic"]]),
    ]  # fmt: skip
    counts = [[nice(name), len(group), link(min(group, key=lambda r: len(r["powers"]))) if group else ""] for name, group in traps]
    picks = [
        ("Highest even power", max((r for r in simple if r["group"] == "even asphere"), key=lambda r: r["highest_power"])),
        ("Highest power in a lens with odd powers", max(odd, key=lambda r: r["highest_power"])),
        ("Most terms on one surface", max(simple, key=lambda r: r["most_terms"])),
        ("Most aspheric surfaces", max(simple, key=lambda r: r["aspheric_surfaces"])),
        ("Oldest patent with aspheric terms", min(asphere, key=lambda r: r["published"])),
    ]
    values = [nice(f"r^{picks[0][1]['highest_power']}"), nice(f"r^{picks[1][1]['highest_power']}"), picks[2][1]["most_terms"],
              picks[3][1]["aspheric_surfaces"], picks[4][1]["published"][:4]]  # fmt: skip
    counted = table(["what", "lenses", "a short example"], counts)
    return [*counted, "", *table(["record", "value", "lens"], [[name, str(v), link(r)] for (name, r), v in zip(picks, values)])]


# --- Charts ----------------------------------------------------------------------------------

KIND_COLORS = {
    "spheres only": "#9aa0a6", "conic only": "#f2a600", "even asphere": "#257de0", "odd asphere": "#f47230",
    "other": "#ee7fac", "Forbes Q": "#6a4ce2", "freeform": "#00a888",
}  # fmt: skip
ORDER_COLORS = dict(zip([n for n, _ in ORDERS], ("#b6d5f8", "#84b9f3", "#519ced", "#2370cd", "#0f4a96", "#e76624")))


def chart(name, title, names, rows, colors):
    """Stacked bars, one per period with at least 10 lenses, as an SVG that reads well on light and dark pages."""
    rows = [(period, counts) for period, counts in rows if sum(counts) >= 10]
    left, width, step, top = 120, 560, 30, 66
    parts, x = [], 0
    for label in names:
        parts.append(f'<rect x="{x}" y="36" width="12" height="12" rx="2" fill="{colors[label]}"/>')
        shown = re.sub(r"\^(\d+)", lambda m: "".join("⁰¹²³⁴⁵⁶⁷⁸⁹"[int(d)] for d in m[1]), label)
        parts.append(f'<text x="{x + 17}" y="46">{shown}</text>')
        x += 32 + 6.6 * len(shown)
    for i, (label, counts) in enumerate(rows):
        y, x, total = top + i * step, left, sum(counts)
        parts.append(f'<text x="{left - 10}" y="{y + 15}" text-anchor="end">{label}</text>')
        for color, count, kind in zip((colors[n] for n in names), counts, names):
            size = width * count / total
            if count:
                parts.append(f'<rect x="{x:.1f}" y="{y}" width="{max(size - 1.5, 0.8):.1f}" height="21" fill="{color}">'
                             f"<title>{label}, {kind}: {count:,} of {total:,}</title></rect>")  # fmt: skip
            x += size
        parts.append(f'<text x="{left + width + 8}" y="{y + 15}">{total:,}</text>')
    height = top + len(rows) * step + 6
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 750 {height}" width="750" height="{height}" role="img">\n'
           "<style>text{font:13px system-ui,sans-serif;fill:#24292f}.t{font-weight:600;font-size:15px}"
           "@media(prefers-color-scheme:dark){text{fill:#e6edf3}}</style>\n"
           f'<text class="t" x="0" y="18">{title}</text>\n' + "\n".join(parts) + "\n</svg>\n")  # fmt: skip
    (CATALOG / f"prescriptions-{name}.svg").write_text(svg, encoding="utf-8")


def main():
    with open(CATALOG / "designs.csv", encoding="utf-8", newline="") as file:
        lenses = list(csv.DictReader(file))
    rows = [read(lens) for lens in lenses]
    last = max(int(r["published"][:4]) for r in rows)
    PERIODS[:] = [(a, b, name if b <= last else f"since {a}") for a, b, name in PERIODS if a <= last]
    with open(CATALOG / "prescriptions.csv", "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    # A collection or a paper has no date that tells when people started to use a form.
    patents = [r for r in rows if r["lens"][:2].isupper()]
    types = {x["path"]: x["type"] for x in lenses}
    owners = {x["path"]: x["owner"] for x in lenses}
    sections = {
        "forms": forms_table(rows),
        "kinds": kinds_section(patents),
        "orders": orders_section(patents),
        "uses": uses_section(patents, types),
        "owners": owners_section(patents, owners),
        "rare": rare_section(rows),
        "extremes": extremes_section(rows),
    }
    path = ROOT / "PRESCRIPTIONS.md"
    text = path.read_text(encoding="utf-8")
    for mark, lines in sections.items():
        body = "\n".join(lines)
        pattern = rf"(<!-- {mark} -->\n).*?(<!-- end of {mark} -->)"
        text, found = re.subn(pattern, lambda m: f"{m[1]}\n{body}\n\n{m[2]}", text, flags=re.S)
        if not found:
            raise SystemExit(f"PRESCRIPTIONS.md has no <!-- {mark} --> mark")
    path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
