"""Checks that every source, lens and coating follows its format and rewrites catalog/designs.csv.

    python tools/check_format.py

Needs jsonschema, for the coatings.
"""

import csv
import sys

import coating_format
import section_format
from atlas import ROOT, expected, header, lens_files, lens_id, section, tables

LENS_KEYS = [
    "lens", "source", "example", "type", "elements", "surfaces", "materials", "configurations",
    "object", "wavelength_um", "reading",
]  # fmt: skip
OPTIONAL_KEYS = [
    "focal_length_mm", "f_number", "half_field_deg", "magnification", "numerical_aperture",
    "object_field_mm",
]  # fmt: skip
SECTIONS = [
    "Description", "Conventions", "System", "Prescription", "Expected results",
    "Printed but not compared", "Notes",
]  # fmt: skip
OPTIONAL_SECTIONS = {"Notes"}
COLUMNS = ["id", "quantity", "conditions", "value", "unit", "tolerance", "evidence", "where"]
SOURCE_KEYS = ["source", "kind", "published", "language", "text", "rights"]


def check_lens(path):
    text = path.read_text(encoding="utf-8")
    head = header(text)
    for key in LENS_KEYS:
        if not head.get(key):
            yield f"header has no {key}"
    for key in head.keys() - set(LENS_KEYS) - set(OPTIONAL_KEYS):
        yield f"unknown header key {key}"
    if head.get("reading") not in ("program", "AI", "person", "LensLibrary"):
        yield f"reading is {head.get('reading')}"
    folder = "/".join(lens_id(path).split("/")[-2:])
    if head.get("lens") != folder:
        yield f"lens is {head.get('lens')}, the folder is {folder}"

    titles = [part.partition("\n")[0].strip() for part in text.split("\n## ")[1:]]
    if titles != [s for s in SECTIONS if s in titles]:
        yield f"sections are unknown or out of order: {titles}"
    missing = [s for s in SECTIONS if s not in titles and s not in OPTIONAL_SECTIONS]
    if missing:
        yield f"sections missing: {missing}"
        return
    if not tables(section(text, "Prescription")):
        yield "no prescription table"
    yield from section_format.problems(text)

    rows = expected(text)
    if list(rows[0]) != COLUMNS:
        yield f"columns of the expected results are {list(rows[0])}"
        return
    ids = [row["id"] for row in rows]
    if len(ids) != len(set(ids)):
        yield "an id is used twice"
    for row in rows:
        try:
            float(row["value"])
            if not float(row["tolerance"]) > 0:
                raise ValueError
        except ValueError:
            yield f"{row['id']}: value or tolerance is not a number"
        if row["evidence"] not in ("printed", "plot", "zemax"):
            yield f"{row['id']}: evidence is {row['evidence']}"

    source = path.parents[1] / "source.md"
    if not source.exists():
        yield "no source.md in the folder above"
        return
    source_head = header(source.read_text(encoding="utf-8"))
    for key in SOURCE_KEYS:
        if not source_head.get(key):
            yield f"source.md has no {key}"
    if source_head.get("source") != head.get("source"):
        yield "source differs from the one in source.md"


def catalog():
    fields = ["path", *LENS_KEYS, *OPTIONAL_KEYS, "title", "published", "owner"]
    fields += ["printed_values", "plot_values"]
    with open(ROOT / "catalog" / "designs.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fields, restval="", lineterminator="\n")
        writer.writeheader()
        for path in lens_files():
            text = path.read_text(encoding="utf-8")
            source = header((path.parents[1] / "source.md").read_text(encoding="utf-8"))
            evidence = [row["evidence"] for row in expected(text)]
            writer.writerow({
                "path": lens_id(path),
                **header(text),
                "title": text.splitlines()[0].lstrip("# "),
                "published": source.get("published", ""),
                "owner": source.get("owner", ""),
                "printed_values": evidence.count("printed"),
                "plot_values": evidence.count("plot"),
            })


def main():
    problems = [f"{lens_id(p)}: {m}" for p in lens_files() for m in check_lens(p)]
    print("\n".join(problems) or f"{len(lens_files())} lenses, no problems")
    if not problems:
        catalog()
    coatings = coating_format.all_problems()
    print("\n".join(coatings) or f"{len(coating_format.coating_files())} coatings, no problems")
    return bool(problems or coatings)


if __name__ == "__main__":
    sys.exit(main())
