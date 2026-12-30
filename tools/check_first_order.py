"""Recalculates focal lengths and back focus from the tables in lens.md, without an optics package.

    python tools/check_first_order.py

It only covers centered lenses with radius, index and thickness, which are those that a program
read. It finds mistakes in the lens files: a table that was written wrongly does not give the
printed focal length. Values that the notes name as doubtful are only counted. Exits with 1 if any other
value does not follow.
"""

import math
import re
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor

from atlas import expected, header, lens_files, lens_id, section, tables


def number(text):
    return math.inf if text == "infinity" else float(text)


def radius(cell, plane):
    """A toroid has two radii in its cell: `y: -12.5, x: infinity`."""
    found = re.search(rf"\b{plane}: ([^,]+)", cell)
    return number(found.group(1) if found else cell)


def trace(surfaces):
    """Height and angle after the last surface, and the index there, for a ray at height 1 that
    is parallel to the axis."""
    height, angle, before = 1.0, 0.0, 1.0
    for i, (radius, thickness, index) in enumerate(surfaces):
        angle = (before * angle - height * (index - before) / radius) / index
        before = index
        if i < len(surfaces) - 1:
            height += thickness * angle
    return height, angle, before


def focal_length(surfaces):
    _, angle, index = trace(surfaces)
    return -1 / (index * angle)


def back_focus_shift(surfaces, quantity):
    """From the surface where the source starts to count to the last surface of the table."""
    named = re.search(r"from surface (\d+)", quantity)
    if named:
        last = int(named.group(1)) - 1
    else:
        last = max(i for i, s in enumerate(surfaces) if math.isfinite(s[0]))
    if quantity == "paraxial focus from the last surface of the table":
        return 0.0
    in_air = "thickness / index" in quantity
    return sum(t / (n if in_air else 1.0) for _, t, n in surfaces[last:-1])


def check(path):
    text = path.read_text(encoding="utf-8")
    if header(text).get("reading") != "program":
        return []
    rows = [r for r in tables(section(text, "Prescription"))[0] if r["material"]]  # no image row
    moving = tables(section(text, "System"))
    moving = moving[0] if moving else [{}]

    def surfaces(position, plane="y"):
        def space(cell):
            if not cell:  # nothing behind the pupil of the eye
                return 0.0
            return float(position[cell] if cell in position else cell)

        return [
            (
                1 / (1 / radius(row["radius"], plane) + 2 * row["A2"])
                if "A2" in row
                else radius(row["radius"], plane),
                space(row["thickness"]),
                1.0 if row["material"] == "air" else float(row["material"].split(" / ")[0]),
            )
            for row in rows
        ]

    # A term in r^2 bends the vertex as well.
    for table in tables(section(text, "Prescription"))[1:]:
        for row in table:
            if float(row.get("A2", 0)):
                rows[int(row["surface"]) - 1]["A2"] = float(row["A2"])

    results = []
    for row in expected(text):
        found = re.search(r"position (\d+)", row["conditions"])
        plane = "x" if "XZ plane" in row["quantity"] else "y"
        lens = surfaces(moving[int(found.group(1)) - 1 if found else 0], plane)
        element = re.match(r"focal length of element (\d+)", row["quantity"])
        if element:
            label = re.compile(rf"\belement {element.group(1)}\b")
            first = next(i for i, r in enumerate(rows) if label.search(r["remarks"]))
            pair = lens[first : first + 2]
            pair[1] = (pair[1][0], pair[1][1], 1.0)
            value = focal_length(pair)
        elif re.fullmatch(r"focal length( in the (XZ|YZ) plane)?", row["quantity"]):
            value = focal_length(lens)
        elif row["quantity"].startswith("paraxial focus"):
            height, angle, index = trace(lens)
            in_air = "thickness / index" in row["quantity"]
            value = -height / angle / (index if in_air else 1.0)
            value += back_focus_shift(lens, row["quantity"])
        else:
            continue
        good = abs(value - float(row["value"])) <= float(row["tolerance"])
        doubtful = f"`{row['id']}`" in section(text, "Notes")
        kind = re.sub(r"\d.*|_.*", "", row["id"]) if not element else "element"
        results.append((lens_id(path), row["id"], kind, float(row["value"]), value, good, doubtful))
    return results


def main():
    with ProcessPoolExecutor() as pool:
        results = [r for part in pool.map(check, lens_files(), chunksize=100) for r in part]
    counts = Counter((r[2], r[5] or ("doubtful" if r[6] else "wrong")) for r in results)
    for kind in sorted({kind for kind, _ in counts}):
        print(
            f"{kind}: {counts[kind, True]} follow from the table, {counts[kind, 'doubtful']} do not and "
            f"are named in the notes, {counts[kind, 'wrong']} others do not"
        )
    wrong = [r for r in results if not r[5] and not r[6]]
    for name, key, _, printed, value, *_ in wrong:
        print(f"{name} {key}: printed {printed:g}, calculated {value:g}")
    return bool(wrong)


if __name__ == "__main__":
    sys.exit(main())
