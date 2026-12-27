"""Writes source.md, text.md, lens.md and catalog/examined.csv from patents read by program.

    python tools/import_patents.py <LensLibrary checkout> <folder with patent texts>

The lens tables come from ``benchmarks/bulk`` on the branch ``optiland-files`` of
https://github.com/jremillard/LensLibrary, which has the program that reads them. The texts are the
gzipped records of the US patent office's full-text search. A lens.md that exists is left alone, and so
are lenses that catalog/same_lenses.csv leaves out because another source has them.
"""

import argparse
import csv
import gzip
import html
import json
import re
import textwrap
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from decimal import Decimal
from functools import partial
from pathlib import Path

import examined
from atlas import DESIGNS, ROOT

LINES = {"d": (0.5876, 587.6), "e": (0.5461, 546.1)}
UNSURE = 1e6  # an object distance beyond this many mm is written as infinity


# --- Texts -----------------------------------------------------------------------------------


def clean(markup):
    if not markup:
        return ""
    text = re.sub(r"<br\s*/?>|</(p|div|tr|h\d|li|table)>", "\n", markup)
    text = re.sub(r"<sup>(.*?)</sup>", r"^\1", text)
    text = re.sub(r"<sub>(.*?)</sub>", r"_\1", text)
    text = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"</t[dh]>", " ", text)))
    text = text.replace("\u200c", "")
    return re.sub(r"\n\s*\n+", "\n\n", "\n".join(line.rstrip() for line in text.split("\n"))).strip()


def patent_text(record, title, source):
    parts = [
        f"# {title}",
        f"Text of {source} as published by the US patent office. It is included for reference and "
        "is not covered by\nthe MIT license of this repository. The office's text can have reading "
        "errors in its numbers. The PDF\nis the original: see [source.md](source.md).",
    ]
    names = {
        "abstractHtml": "Abstract",
        "briefHtml": "Background and drawings",
        "descriptionHtml": "Description",
        "claimsHtml": "Claims",
    }
    parts += [f"## {name}\n\n{clean(record[key])}" for key, name in names.items() if clean(record.get(key))]
    return "\n\n".join(parts) + "\n"


def person(short):
    """``Foo; Leslie D. et al.`` in the order it is spoken."""
    others = " and others" if "et al" in short else ""
    return " ".join(reversed(short.replace(" et al.", "").split("; "))) + others


# --- Numbers and tables ----------------------------------------------------------------------


def plain(value):
    text = format(Decimal(repr(float(value))), "f")
    return text.rstrip("0").rstrip(".") if "." in text else text


def scientific(value):
    if not value:
        return "0"
    digits = len(Decimal(repr(float(value))).normalize().as_tuple().digits)
    return f"{value:.{digits - 1}E}"


def table(columns, rows):
    lines = ["| " + " | ".join(columns) + " |", "|" + "---|" * len(columns)]
    return "\n".join(lines + ["| " + " | ".join(str(c) for c in row) + " |" for row in rows])


def span(values, digits=3):
    values = [v for v in values if v is not None]
    if not values:
        return "not given"
    low, high = f"{values[0]:.{digits}f}", f"{values[-1]:.{digits}f}"
    low, high = (v.rstrip("0").rstrip(".") for v in (low, high))
    return low if low == high else f"{low} to {high}"


# --- The lens --------------------------------------------------------------------------------


def folder_name(design, taken):
    example = design["example"] or f"table {design['table']}"
    words = re.sub(r"numerical value|numerical|practical|working", "", example.lower()).split()
    name = "-".join(words)
    if name in taken:
        name += f"-table-{design['table']}"
    return name


def element_fronts(surfaces):
    """Front surfaces of the elements with power."""

    def curved(s):
        return bool(s["radius"]) or "2" in s.get("asphere", {})

    pairs = enumerate(zip(surfaces, surfaces[1:]))
    return [i for i, (a, b) in pairs if "index" in a and (curved(a) or curved(b))]


def kind(design):
    focal = [abs(p["printed"]["focal_length"]) for p in design["positions"]]
    half = design["positions"][0]["half_field_deg"]
    aspheres = sum("asphere" in s for s in design["surfaces"])
    if "wavelength_um" in design:
        return "infrared lens"
    if max(focal) > 1.02 * min(focal):
        return "zoom lens"
    if len(focal) > 1:
        return "lens with several focus positions"
    if half and half >= 45:
        return "wide-angle lens"
    if half and half < 12:
        return "telephoto lens"
    if focal[0] < 10 and aspheres >= len(design["surfaces"]) / 2:
        return "miniature camera lens"
    return "camera lens"


def tolerance(quantity, printed, focal):
    share = 0.02 if quantity == "image_height" else 0.008 if "element" in quantity else 0.004
    digits = len(repr(float(printed)).partition(".")[2])
    rounding = 0.51 * 10**-digits if abs(printed) < 30 else 0.0
    slack = 0.0005 * abs(focal) if quantity.startswith("back_focus") else 0.0
    return float(f"{max(share * abs(printed), 0.006, rounding, slack):.3g}")


BACK_FOCUS = {
    "back_focus": ("bf", "paraxial focus from the last surface of the table"),
    "back_focus_with_cover_glass": ("bf", "paraxial focus from the last surface with power"),
    "back_focus_in_air": (
        "bf",
        "paraxial focus from the last surface with power, plane plates counted as thickness / index",
    ),
}


def expected_rows(design, where):
    """Yields (row, quantity in the library's files, position)."""
    many = len(design["positions"]) > 1
    for position, settings in enumerate(design["positions"], start=1):
        printed = settings["printed"]
        suffix, at = (f"_{position}", f"position {position}") if many else ("", "")
        for quantity, value in printed.items():
            unit_tolerance = tolerance(quantity, value, printed["focal_length"])
            if quantity == "focal_length":
                name, text, condition = f"f{suffix}", "focal length", at
            elif quantity in BACK_FOCUS:
                name, text = BACK_FOCUS[quantity]
                name, condition = name + suffix, at
            elif quantity == "image_height":
                name, text = f"ih{suffix}", "image height of the chief ray, magnitude"
                condition = f"{settings['half_field_deg']} deg" + (f", {at}" if at else "")
            elif position > 1:
                continue
            else:
                number = quantity.rsplit("_", 1)[1]
                name = f"f_element{number}"
                text, condition = f"focal length of element {number} in air", ""
            row = (name, text, condition, plain(value), "mm", plain(unit_tolerance), "printed", where)
            yield row, quantity, position


def description(patent, design, count, aspheres):
    focal = [p["printed"]["focal_length"] for p in design["positions"]]
    owner = f" by {patent['assignee']}" if patent["assignee"] else ""
    shapes = f"{aspheres} aspheric surfaces" if aspheres > 1 else "one aspheric surface"
    article = "An" if kind(design)[0] in "aeiou" else "A"
    text = f"{article} {kind(design)}{owner} from the patent \"{patent['title']}\". It has {count} "
    text += "elements " + (f"and {shapes}." if aspheres else "with spherical surfaces only.")
    text += f" The focal length is {span(focal)} mm"
    f_number = span([p["f_number"] for p in design["positions"]], 2)
    half = span([p["half_field_deg"] for p in design["positions"]], 2)
    if f_number != "not given":
        text += f" at f/{f_number}"
    if half != "not given":
        text += f", with a half field of {half} degrees"
    if len(focal) > 1:
        text += f". The table gives {len(focal)} positions"
    return text + "."


def wrap(text, width=100, indent=""):
    return "\n".join(
        textwrap.wrap(text, width, subsequent_indent=indent, break_long_words=False, break_on_hyphens=False)
    )


def bullets(items):
    return "\n".join(wrap(f"- {item}", indent="  ") for item in items)


def lens_text(source, folder, patent, design, differences):
    surfaces, positions = design["surfaces"], design["positions"]
    many = len(positions) > 1
    fronts = element_fronts(surfaces)
    aspheric = [(i, s) for i, s in enumerate(surfaces, 1) if s.get("asphere") or s.get("conic")]
    powers = sorted({int(p) for _, s in aspheric for p in s.get("asphere", {})})
    infrared = "wavelength_um" in design
    wave = design["wavelength_um"] if infrared else LINES[design["line"]][0]
    distance = design["object_distance"]
    finite = distance is not None and distance < UNSURE
    where = f"TABLE-US-{design['table']:05d} or the text next to it"
    moving = {i: f"d{i}" for i, s in enumerate(surfaces, 1) if isinstance(s["thickness"], list)}
    stop = next((i for i, s in enumerate(surfaces, 1) if s.get("stop")), None)
    focus_only = design["image_distance"] != "printed"

    name = design["example"] or f"Table {design['table']}"
    odd = any(p % 2 for p in powers)
    shapes = ["sphere"] if len(aspheric) < sum(bool(s["radius"]) for s in surfaces) else []
    if any(s.get("asphere") for _, s in aspheric):
        shapes.append("odd asphere" if odd else "even asphere")
    if any(s.get("conic") and not s.get("asphere") for _, s in aspheric):
        shapes.append("conic")
    head = {
        "lens": f"{source}/{folder}",
        "source": source,
        "example": f"{name}, TABLE-US-{design['table']:05d} in text.md",
        "type": kind(design),
        "elements": len(fronts),
        "surfaces": ", ".join(shapes),
        "materials": "constant index" if infrared else "model glass",
        "configurations": len(positions),
        "object": "finite" if finite else "infinity",
        "focal_length_mm": span([p["printed"]["focal_length"] for p in positions]),
        "f_number": span([p["f_number"] for p in positions], 2),
        "half_field_deg": span([p["half_field_deg"] for p in positions], 2),
        "wavelength_um": plain(wave),
        "reading": "program",
    }
    title = f"{kind(design).capitalize()}, {len(fronts)} elements, {head['focal_length_mm']} mm"
    if head["f_number"] != "not given":
        title += f", f/{head['f_number']}"

    conventions = [
        "Lengths in mm. A radius is positive if its center of curvature is to the right.",
        "Thickness is the distance to the next surface.",
    ]
    if infrared:
        note = f" ({design['wavelength_note']})" if design.get("wavelength_note") else ""
        conventions.append(f"Materials are the refractive index at {plain(wave)} um{note}.")
    else:
        line, nm = design["line"], LINES[design["line"]][1]
        conventions.append(f"Index and Abbe number are at the {line} line ({nm} nm).")
    if aspheric:
        conventions.append(
            "Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and "
            "r is the distance from the axis. K is the usual conic constant (0 is a sphere)."
        )
        if design["conic_reading"] != "K" and any("conic" in s for s in surfaces):
            conventions.append("The patent prints 1 + K. The table below has K.")

    system = [f"Object at a distance of {plain(distance)} from surface 1." if finite else "Object at infinity."]
    if stop is None:
        needed = any("image_height" in p["printed"] for p in positions)
        system.append(
            "Stop: not given. Use surface 1." + ("" if needed else " No expected value depends on it.")
        )
    elif design["stop"] == "printed":
        system.append(f"Stop: surface {stop}.")
    else:
        system.append(
            f"Stop: not marked. Surface {stop} is the only plane surface in air, so it is taken as the stop."
        )
    system.append(
        "Entrance pupil diameter: focal length divided by F-number."
        if all(p["f_number"] for p in positions)
        else "F-number: not given in the lens table"
        + (" for every position" if any(p["f_number"] for p in positions) else "")
        + ". No expected value depends on it. Use F/4 for drawings."
    )
    if any(p["half_field_deg"] is None for p in positions):
        some = any(p["half_field_deg"] for p in positions)
        system.append("Field: not given in the lens table" + (" for every position." if some else "."))
    else:
        system.append(f"Half field: {'see the table' if many else str(positions[0]['half_field_deg']) + ' degrees'}.")
    system.append(
        "Image plane: the patent does not print its distance. The last thickness is the paraxial focus."
        if focus_only
        else "Image plane at the printed distance, the last thickness."
    )
    blocks = [bullets(system)]
    if many:
        columns = ["position", "focal length", "F-number", "half field (deg)", *moving.values()]
        rows = []
        for k, p in enumerate(positions):
            optional = ["not given" if v is None else plain(v) for v in (p["f_number"], p["half_field_deg"])]
            row = [k + 1, plain(p["printed"]["focal_length"]), *optional]
            rows.append(row + [plain(surfaces[i - 1]["thickness"][k]) for i in moving])
        blocks.append(table(columns, rows))
        blocks.append("The spaces d change between the positions. Their numbers are those of the surface before them.")

    rows = []
    element = {i + 1: n for n, i in enumerate(fronts, 1)}
    for i, s in enumerate(surfaces, 1):
        remarks = []
        if s["label"] != str(i):
            remarks.append(f"{s['label']} in the patent")
        if i in element:
            remarks.append(f"element {element[i]}")
        if s.get("stop"):
            remarks.append("stop")
        if s.get("asphere"):
            remarks.append("asphere")
        elif s.get("conic"):
            remarks.append("conic")
        if i == len(surfaces):
            remarks.append("to the image")
        material = "air"
        if "index" in s:
            material = plain(s["index"]) + (f" / {plain(s['abbe'])}" if s.get("abbe") else "")
        radius = plain(s["radius"]) if s["radius"] else "infinity"
        rows.append((i, radius, moving.get(i) or plain(s["thickness"]), material, ", ".join(remarks)))
    prescription = [table(["surface", "radius", "thickness", "material", "remarks"], rows)]
    if not infrared:
        prescription.append("Materials are index / Abbe number.")
    if aspheric:
        # Up to seven terms side by side, so that the table stays readable.
        for start in range(0, max(len(powers), 1), 7):
            part = powers[start : start + 7]
            columns = ["surface", *(["K"] if not start else []), *(f"A{p}" for p in part)]
            rows = []
            for i, s in aspheric:
                conic = [plain(s.get("conic", 0.0))] if not start else []
                rows.append([i, *conic, *(scientific(s.get("asphere", {}).get(str(p), 0.0)) for p in part)])
            prescription.append(table(columns, rows))

    expected, doubts = [], []
    for row, quantity, position in expected_rows(design, where):
        expected.append(row)
        found = differences.get((position, quantity))
        if found:
            doubts.append(f"`{row[0]}` ({found})")

    notes = [
        "The tables were read by a program and not by a person. A lens was only taken if the printed focal "
        "length follows from the table at every position, at least one other printed number agrees, and "
        "real rays focus at the image plane.",
    ]
    if design.get("asphere_reading"):
        notes.append(
            "The text of the patent does not show blank cells, so it was not clear to which surfaces some "
            "aspheric terms belong. The arrangement with the sharpest focus was taken."
        )
    if doubts:
        notes.append(
            "**Doubtful values:** two independent ray tracers agree with each other but not with these: "
            + ", ".join(doubts)
            + ". The patent means something else, or the number was misread."
        )

    parts = [
        f"# {title}",
        "\n".join(f"- {key}: {value}" for key, value in head.items()),
        "## Description",
        wrap(description(patent, design, len(fronts), sum(bool(s.get("asphere")) for s in surfaces))),
        "## Conventions",
        bullets(conventions),
        "## System",
        *blocks,
        "## Prescription",
        *prescription,
        "## Expected results",
        table(["id", "quantity", "conditions", "value", "unit", "tolerance", "evidence", "where"], expected),
        "## Printed but not compared",
        "- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.",
        "## Notes",
        bullets(notes),
    ]
    return "\n\n".join(parts) + "\n"


# --- Files ----------------------------------------------------------------------------------


def source_text(source, number, record, lenses):
    owner = (record["assigneeName"] or ["none named"])[0]
    items = "\n".join(f"- [{folder}]({folder}/lens.md)" for folder in lenses)
    return f"""# {record['inventionTitle']}

- source: {source}
- kind: patent
- country: US
- number: {number}
- inventor: {person(record['inventorsShort'] or '')}
- owner: {owner}
- published: {record['datePublished'][:10]}
- language: English
- text: text.md, complete
- rights: published US patent. The text is not covered by the MIT license.

## Links

- [PDF at the US patent office](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/{number})

## Lenses in this file

{items}
"""


def rounded(thickness):
    if isinstance(thickness, list):
        return [round(t, 6) for t in thickness]
    return round(thickness, 6)


def left_out():
    """Lenses that another source has, with the lens that stands for them."""
    with open(ROOT / "catalog" / "same_lenses.csv", encoding="utf-8") as file:
        return {r["lens"]: r["same_as"] for r in csv.DictReader(file) if r["action"] == "left out"}


def convert(path, guid, differences, texts):
    patent = json.loads(path.read_text(encoding="utf-8"))
    _, number, kind_code = guid.split("-")
    source = f"US{number}{kind_code}"
    folder = DESIGNS / "US" / number[:-3] / source
    record = json.loads(gzip.open(texts / f"{guid}.gz").read())
    taken, names, skipped = [], [], left_out()
    for design in patent["designs"]:
        name = folder_name(design, taken)
        taken.append(name)
        if f"{folder.relative_to(DESIGNS).as_posix()}/{name}" in skipped:
            continue
        names.append(name)
        target = folder / name / "lens.md"
        if target.exists():
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        if design["image_distance"] != "printed":  # calculated, so more digits say nothing
            design["surfaces"][-1]["thickness"] = rounded(design["surfaces"][-1]["thickness"])
        found = differences.get(design["design"], {})
        target.write_text(lens_text(source, name, patent, design, found), encoding="utf-8")
    if not names:
        return 0
    about = folder / "source.md"
    if not about.exists():
        about.write_text(source_text(source, number, record, names), encoding="utf-8")
        (folder / "text.md").write_text(patent_text(record, record["inventionTitle"], source), encoding="utf-8")
    else:
        text = about.read_text(encoding="utf-8")
        missing = [n for n in names if f"]({n}/lens.md)" not in text]
        about.write_text(text + "".join(f"- [{n}]({n}/lens.md)\n" for n in missing), encoding="utf-8")
    return len(names)


# --- The list of examined patents ------------------------------------------------------------

REASONS = {
    "focal length": "the table does not give the printed focal length",
    "zoom focal length": "the table does not give the printed focal length at every zoom position",
    "element focal lengths": "most printed focal lengths of the elements do not follow",
    "image plane": "the light does not focus at the printed image plane",
    "axis spot": "real rays do not focus on the axis",
    "axis spot in Optiland": "real rays do not focus on the axis",
    "field spots": "real rays do not focus in the field",
    "no second value": "only the focal length is printed, nothing else to compare",
    "no aperture to test aspheres": "no F-number, so the aspheres can't be tested",
    "no printed focal length": "no printed focal length found",
    "thickness": "a distance could not be read",
    "zoomvars": "the distances of the zoom positions could not be read",
}


def table_reasons(text):
    """``2x axis spot; image plane | 1x same lens as US 7158315 design 1`` in plain words."""
    count, same = Counter(), Counter()
    for part in filter(None, text.split(" | ")):
        number, reason = part.split("x ", 1)
        other = re.match(r"same lens as US (\w+)", reason)
        if other:
            same[f"US{other.group(1)}"] += int(number)
        else:
            count[" and ".join(REASONS.get(r, r) for r in reason.split("; "))] += int(number)
    parts = [f"{n} the same as in {other}" for other, n in same.most_common()]
    return "; ".join(parts + [f"{n}: {reason}" for reason, n in count.most_common()])


def examined_row(row, texts):
    """One line of catalog/examined.csv from one of the library's patents_searched.csv."""
    _, number, kind_code = row["guid"].split("-")
    source = f"US{number}{kind_code}"
    folder = DESIGNS / "US" / number[:-3] / source
    lenses = len(list(folder.glob("*/lens.md")))
    reason = table_reasons(row["reasons"])
    others = int(row["rejected"]) + int(row["unread"])
    again = "no"
    if row["result"] == "no lens table":
        verdict = "unread"
        record = json.loads(gzip.open(texts / f"{row['guid']}.gz").read())
        words = " ".join(clean(record.get(key)) for key in ("briefHtml", "descriptionHtml"))
        if len(re.findall(r"\d*\.\d{2,}", words)) < 30:
            reason = "the text has hardly any numbers, so a lens table can only be in the PDF"
            again = "look at the PDF"
        else:
            reason = "the text has numbers, but the program found no lens table in it"
            again = "read by AI or person"
    elif lenses:
        verdict = "used"
        again = "only the other tables, by AI or person" if others else "no"
    elif row["result"] in ("kept", "duplicate"):
        verdict = "duplicate"
        again = "only the other tables, by AI or person" if others else "no"
    else:
        verdict = "rejected" if row["result"] == "rejected" else "unread"
        again = "read by AI or person, the program may have misread it"
    skipped = [(a, b) for a, b in left_out().items() if f"/{source}/" in a]
    more = [f"{a.split('/')[-1]} is the same as {'/'.join(b.split('/')[2:])}" for a, b in skipped]
    if reason and row["result"] != "no lens table":
        more.append(f"other lens tables: {reason}" if lenses else f"lens tables: {reason}")
    return {
        "source": source,
        "published": row["date"],
        "owner": row["assignee"],
        "title": row["title"],
        "verdict": verdict,
        "lenses": lenses,
        "reason": "; ".join(more) if row["result"] != "no lens table" else reason,
        "look_again": again,
        "special_features": row["special_features"],
        "read_by": "program",
        "examined": "2026-12-27",
    }


def design_number(name, count):
    """The number of a lens in its patent from the library's name, such as 10007087b."""
    letters = re.search(r"[a-z]*$", name).group()
    if count == 1 or not letters:
        return 1
    number = 0
    for letter in letters:
        number = 26 * number + ord(letter) - 96
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("library", type=Path)
    parser.add_argument("texts", type=Path)
    args = parser.parse_args()
    bulk = args.library / "benchmarks" / "bulk"
    with open(bulk / "patents_searched.csv", encoding="utf-8") as file:
        searched = list(csv.DictReader(file))
    guids = {row["patent"]: row["guid"] for row in searched}
    differences = defaultdict(lambda: defaultdict(dict))
    with open(bulk / "mismatches.csv", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            if row["cause"].startswith("The independent ray tracer gives the same"):
                patent = re.match(r"(RE)?\d+", row["design"]).group()
                place = int(row["position"]), row["quantity"]
                differences[patent][row["design"]][place] = f"calculated {row['optiland']}"
    paths = sorted((bulk / "designs").glob("*.json"))
    jobs = []
    for path in paths:
        patent = path.stem[2:]
        number = len(json.loads(path.read_text(encoding="utf-8"))["designs"])
        found = {design_number(k, number): dict(v) for k, v in differences[patent].items()}
        jobs.append((path, guids[patent], found))
    with ProcessPoolExecutor() as pool:
        print(sum(pool.map(partial(convert, texts=args.texts), *zip(*jobs), chunksize=20)), "lenses")
        rows = list(pool.map(partial(examined_row, texts=args.texts), searched, chunksize=100))
    by_hand = [r for r in examined.load() if r["read_by"] != "program"] if examined.LIST.exists() else []
    known = {examined.key(r["source"]) for r in by_hand}
    examined.save(by_hand + [r for r in rows if examined.key(r["source"]) not in known])


if __name__ == "__main__":
    main()
