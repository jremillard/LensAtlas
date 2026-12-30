"""Checks the sections System and Prescription of a lens for check_format.py.

FORMAT.md, "Lines of the System section", explains the lines. Every list item there has to start
with one of the forms below. More sentences may follow.
"""

import re

from atlas import section, tables

N = r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?"  # a number
P = r"\(-?[\d.]+, -?[\d.]+\)"  # a point
END = r"(?:\.$|\. .*)"  # the end of the form, and then free text
DRAW = rf"No expected value depends on it\. Use (?:F/{N}|an entrance pupil of {N} mm) for drawings"

FORMS = {
    "object": [
        rf"Object at infinity{END}",
        rf"Object at a distance of {N} from surface \d+(?:, .*)?{END}",
        rf"The object distance from surface \d+ changes: see the table{END}",
        rf"Object: .*{END}",
    ],
    "stop": [
        rf"Stop: surface \d+(?:, .*)?{END}",
        rf"Stop: {N} behind surface \d+, as printed in the patent{END}",
        rf"Stop: {N} behind surface \d+, from the Zemax file{END}",
        rf"Stop: {N} behind surface \d+, the middle of the space{END}",
        rf"Stop: {N} behind surface \d+, calculated{END}",
        rf"Stop: behind surface \d+, at the distance s\d+ in the table, "
        rf"(?:as printed in the patent|from the Zemax file){END}",
        rf"Stop: {N} in front of surface 1{END}",
        rf"Stop: {N} in front of surface 1, as printed in the patent{END}",
        rf"Stop: (?:not given(?: in the text)?|not read here)\. Use surface \d+\. No expected value depends on it{END}",
        rf"Stop: (?:not given(?: in the text)?|not read here){END}",
        rf"Stop: not given as one surface{END}",
        rf"Stop: not marked\. Surface \d+ is the only plane surface in air, so it is taken as the stop{END}",
        rf"Stop in [xy]: surface \d+(?:, .*)?{END}",
    ],
    "aperture": [
        rf"Entrance pupil diameter: focal length divided by F-number{END}",
        rf"Entrance pupil diameter: 2 × focal length × numerical aperture(?: = {N})?{END}",
        rf"Entrance pupil diameter:? {N}{END}",
        rf"Entrance pupil diameter: not given(?: in the text)?\. Use {N}\. No expected value depends on it{END}",
        rf"F-number {N} \(.*\){END}",
        rf"F-number {N} in both directions{END}",
        rf"F-number: not given(?: in the lens table| in the text)?(?: for every position)?\. {DRAW}{END}",
        rf"F-number: {N} is printed, but use F/{N}, see the notes{END}",
        rf"Aperture: (?:not given(?: in the text)?|not read here)\. {DRAW}{END}",
        rf"Aperture: not given(?: in the text)?{END}",
        rf"Aperture: numerical aperture {N}(?: on the side of the specimen)?{END}",
        rf"Aperture: numerical aperture at the specimen, see the table{END}",
        rf"Aperture: an entrance pupil diameter of {N} at the strongest magnification{END}",
        rf"Aperture: {N} mm diameter at the stop{END}",
        rf"Aperture: see the table{END}",
        rf"Numerical aperture at the object {N}(?: in x and {N} in y)?{END}",
    ],
    "field": [
        rf"Half field: {N} degrees{END}",
        rf"Half field: {N} degrees at the weakest magnification{END}",
        rf"Half field: see the table{END}",
        rf"Field: (?:image|object) heights up to {N}{END}",
        rf"Field: not given(?: in the lens table| in the text)?(?: for every position)?{END}",
        rf"Field: not read here{END}",
        rf"Fields, (?:field angle in deg|(?:object|real image|paraxial image) height in mm), in y: "
        rf"{N}(?:, {N})*{END}",
        rf"Fields, (?:field angle in deg|object height in mm),? as \(x, y\): {P}(?:, {P})*{END}",
        rf"Fields of the patent, as points \(x, y\) on the image in mm: .*{END}",
    ],
    "image": [
        rf"Image plane at the printed distance, the last thickness{END}",
        rf"Image plane: .*{END}",
        rf"Image: .*{END}",
        rf"No image: .*{END}",
        rf"Specimen at the printed distance, the last thickness{END}",
        rf"Specimen: at the last surface, .*{END}",
    ],
    "wavelength": [
        rf"Wavelengths: {N}(?:, {N})* um\. The main one is {N} um{END}",
        rf"Wavelengths: .*{END}",
    ],
    "other": [
        rf"The image surface is a sphere with a radius of {N}, not a plane{END}",
        rf"The middle of the light cone at the (?:object|mask|wafer) is .*{END}",
        rf"Rays are (?:not )?aimed at .*{END}",
        rf"The light fills the paraxial entrance pupil{END}",
        rf"Vignetting factors as in Zemax .*{END}",
        rf"The Zemax file has vignetting factors{END}",
        rf"Obscuration: .*{END}",
        rf"The holes and the shadow they cast are ignored{END}",
        rf"Object points in mm that belong to them, .*{END}",
        rf"Index in front of surface \d+: .*{END}",
    ],
}
FORMS = {kind: [re.compile(form) for form in forms] for kind, forms in FORMS.items()}


NEEDED = ("object", "stop", "aperture", "field", "image")  # exactly one line of each kind
SEE_TABLE = {  # columns of the table of positions that "see the table" can mean
    "object": {"object distance"},
    "aperture": {
        "F-number", "entrance pupil diameter", "numerical aperture", "numerical aperture x",
        "numerical aperture y", "stop diameter",
    },
    "field": {"half field (deg)", "image height", "object height"},
}  # fmt: skip


def items(body):
    """The list items of the section, each on one line. Other text and tables are left out."""
    result, inside = [], False
    for line in body.splitlines():
        if line.startswith("- "):
            result.append(line[2:].strip())
            inside = True
        elif inside and line.startswith("  "):
            result[-1] += " " + line.strip()
        elif line.strip() and inside:
            result.append(line.strip())  # not indented: this is no item, so it is reported
        else:
            inside = False
    return result


def kind_of(item):
    return next((k for k, forms in FORMS.items() if any(f.fullmatch(item) for f in forms)), None)


def system_problems(text):
    body = section(text, "System")
    found = {}
    for item in items(body):
        kind = kind_of(item)
        if kind is None:
            yield f"System: unknown wording: {item[:90]}"
        found.setdefault(kind, []).append(item)
    stops = " ".join(found.get("stop", []))
    columns = {c for table in tables(body) for c in (table[0] if table else ())}
    for kind in NEEDED:
        count = len(found.get(kind, []))
        if kind == "stop" and stops.startswith("Stop in "):
            count -= 1  # one line for x and one for y
        if kind == "aperture" and not count and re.search("diameter|full widths", stops):
            count = 1  # the stop has a size, and that is the aperture
        if count != 1:
            yield f"System: {count} lines for the {kind}"
        for item in found.get(kind, []):
            if "see the table" in item and kind in SEE_TABLE and not columns & SEE_TABLE[kind]:
                yield f"System: the table has no column for the {kind}"
    rows = [table for table in tables(section(text, "Prescription")) if table]
    surfaces = {row["surface"] for table in rows if "thickness" in table[0] for row in table}
    for number in re.findall(r"^Stop:.*?surface (\d+)", stops):
        if number not in surfaces:
            yield f"System: the stop is at surface {number}, which does not exist"
    for column in re.findall(r"at the distance (s\d+) in the table", stops):
        if column not in columns:
            yield f"System: the table has no column {column}"


NUMBER = re.compile(r"[-+]?\d+(?:\.\d*)?(?:[eE][-+]?\d+)?")
TERM = re.compile(r"x\^\d+ y\^\d+|Z\d+|Kx?|Ky|r_norm|order|a|b|t \(deg\)|main curve|[XY]AO?[D-G]|BO?[C-G]|Q[C-E]")
GRADIENT = re.compile(r"N(?:[02468]\d|\d*[02468],\d+)")  # N20 is the coefficient of r^2 z^0
REMARKS = {  # what the remarks of these types of surface have to say
    "ideal lens": r"focal length -?[\d.]+",
    "grating": r"[\d.]+ lines/mm, order -?\d+",
    "toroidal grating": r"[\d.]+ lines/mm, order -?\d+",
}
FIRST = {  # the first columns of all tables that a prescription can have
    "surface", "coordinate break", "term", "material", "gradient", "spline", "superconic",
    "surface in the patent",
}  # fmt: skip


def gradient_problems(row):
    """Radial (N0, N1 ...), spherical (center with N0 or D0 ...) or general (term and value)."""
    where = f"Prescription: gradient {row['gradient']}"
    names = row.keys() - {"gradient", "wavelength (um)"}
    if "term" in names or "value" in names:
        if names != {"term", "value"}:
            yield f"{where} needs the columns term and value and no others"
        elif not GRADIENT.fullmatch(row["term"]):
            yield f"{where} has the unknown term {row['term']}"
    elif {"D0", "center"} <= names:
        if any(n != "center" and not re.fullmatch(r"D\d+", n) for n in names):
            yield f"{where} has the columns {sorted(names)}"
    elif "N0" not in names or any(n != "center" and not re.fullmatch(r"N\d+", n) for n in names):
        yield f"{where} has the columns {sorted(names)}"
    for name in names - {"term"}:
        if not NUMBER.fullmatch(row[name]):
            yield f"{where}, {name} is {row[name]}"


def prescription_problems(text):
    """The numbers of the surfaces, and cells that are neither a number nor a name in a table."""
    body = section(text, "Prescription")
    row_of = None
    for line in [*body.splitlines(), ""]:
        if line.startswith("|"):
            width = line.count("|")
            if row_of not in (None, width):
                yield f"Prescription: a row has {width - 1} cells instead of {row_of - 1}"
            row_of = width
        else:
            row_of = None
    all_tables = [table for table in tables(body) if table]
    main = [table for table in all_tables if "thickness" in table[0]]
    if len(main) != 1 or main[0] is not all_tables[0]:
        yield "Prescription: the first table and no other must have a thickness"
        return
    rows = main[0]
    columns = {c for table in tables(section(text, "System")) for c in (table[0] if table else ())}

    def known(cell):
        return NUMBER.fullmatch(cell) or cell.lstrip("-") in columns

    for i, row in enumerate(rows, start=1):
        if row["surface"] != str(i):
            yield f"Prescription: surface {row['surface']} is in row {i}"
        radius, thickness = row["radius"], row["thickness"]
        no_shape = row.get("type") == "coordinate break" and not radius
        if not (no_shape or radius == "infinity" or known(radius) or radius.startswith("y: ")):
            yield f"Prescription: surface {i} has the radius {radius}"
        need = REMARKS.get(row.get("type", ""))
        if need and not re.search(need, row["remarks"]):
            yield f"Prescription: the remarks of surface {i} have no {need}"
        last = i == len(rows) and not thickness
        if not (last or thickness == "infinity" or known(thickness)):
            yield f"Prescription: surface {i} has the thickness {thickness}"
    for table in all_tables[1:]:
        first = next(iter(table[0]))
        if first not in FIRST:
            yield f"Prescription: unknown table with the first column {first}"
        for row in table:
            if first in ("surface", "coordinate break"):
                if not row[first].isdigit() or not 1 <= int(row[first]) <= len(rows):
                    yield f"Prescription: a table names surface {row[first]}"
                for name, cell in row.items():
                    if cell and name not in ("order", "Zemax file") and not known(cell):
                        yield f"Prescription: surface {row[first]}, {name} is {cell}"
            if first == "gradient":
                yield from gradient_problems(row)
            if first == "term" and not TERM.fullmatch(row["term"]):
                yield f"Prescription: unknown term {row['term']}"


def problems(text):
    yield from system_problems(text)
    yield from prescription_problems(text)
