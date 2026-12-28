"""Checks the coating files against their schemas and writes every coating.md from its coating.json.

    python tools/coating_format.py            # checks, changes nothing
    python tools/coating_format.py --write    # writes every coating.md again

Needs jsonschema. tools/check_format.py runs the same checks. coatings/FORMAT.md describes the files.
"""

import csv
import json
import math
import sys
import textwrap

import jsonschema
from atlas import ROOT, header

COATINGS = ROOT / "coatings"
SCHEMAS = COATINGS / "schema"


def coating_files():
    return sorted(COATINGS.rglob("coating.json"))


def coating_path(file):
    """The path below coatings/, such as US/8693/US8693089B2/table-1."""
    return file.parent.relative_to(COATINGS).as_posix()


def load(file):
    def once(pairs):
        if len({key for key, _ in pairs}) < len(pairs):
            raise ValueError("a key is used twice")
        return dict(pairs)

    def refuse(word):
        raise ValueError(f"{word} is not JSON")

    return json.loads(file.read_text(encoding="utf-8"), object_pairs_hook=once, parse_constant=refuse)


def grid(limits):
    count = round((limits["max"] - limits["min"]) / limits["step"])
    return [limits["min"] + i * limits["step"] for i in range(count + 1)]


# --- Schemas ---------------------------------------------------------------------------------


def schema_problems(data, name):
    schema = load(SCHEMAS / name)
    validator = jsonschema.Draft202012Validator(schema)
    for error in sorted(validator.iter_errors(data), key=lambda e: e.json_path):
        yield f"{error.json_path}: {error.message[:200]}"


def table_problems(file, name):
    """Checks a CSV file against its table schema: columns, types, limits, and that no key is used twice."""
    schema = load(SCHEMAS / name)
    fields = schema["fields"]
    with open(file, encoding="utf-8", newline="") as lines:
        rows = list(csv.reader(line for line in lines if not line.startswith("#")))
    names = [field["name"] for field in fields]
    if not rows or rows[0] != names:
        yield f"{file.name}: columns are {rows[0] if rows else 'missing'}, not {names}"
        return
    keys = set()
    for row in rows[1:]:
        if len(row) != len(names):
            yield f"{file.name}: a row has {len(row)} values: {row}"
            return
        for field, text in zip(fields, row):
            limits = field["constraints"]
            if field["type"] == "number":
                try:
                    value = float(text)
                except ValueError:
                    value = math.nan
                good = math.isfinite(value) and limits.get("minimum", value) <= value <= limits.get("maximum", value)
            else:
                good = text in limits["enum"]
            if not good:
                yield f"{file.name}: {field['name']} is {text!r} in {row}"
                return
        key = tuple(row[names.index(part)] for part in schema["primaryKey"])
        if key in keys:
            yield f"{file.name}: {key} appears twice"
            return
        keys.add(key)


def read_table(file):
    with open(file, encoding="utf-8", newline="") as lines:
        return list(csv.DictReader(line for line in lines if not line.startswith("#")))


# --- What a schema can't say -----------------------------------------------------------------


def coating_problems(file):
    try:
        data = load(file)
    except ValueError as error:
        yield f"coating.json: {error}"
        return
    problems = list(schema_problems(data, "coating-1.schema.json"))
    if problems:
        yield from problems
        return
    folder = file.parent
    if data["id"] != "/".join(coating_path(file).split("/")[-2:]):
        yield "the id is not the folder"

    results = data["expected_results"]
    places = [data["incident_medium"], data["substrate"], *data["layers"]]
    places += [row["substrate"] for row in results if "substrate" in row]
    used = {place["material"] for place in places if "material" in place}
    if used != set(data["materials"]):
        yield f"materials used {sorted(used)} and materials listed {sorted(data['materials'])} differ"
    known = load(COATINGS / "materials" / "materials.json")["materials"]
    waves = data["response"]["wavelength_nm"]
    for name, path in data["materials"].items():
        if (folder / path).resolve() != (COATINGS / "materials" / f"{name}.csv").resolve() or name not in known:
            yield f"material {name} is not in coatings/materials"
        elif waves["min"] < known[name]["wavelength_nm"]["min"] or waves["max"] > known[name]["wavelength_nm"]["max"]:
            yield f"material {name} does not cover the wavelengths of the response"

    limits = [data["response"]["wavelength_nm"], data["response"]["angle_deg"]]
    for limit in limits:
        if limit["min"] >= limit["max"] or abs(grid(limit)[-1] - limit["max"]) > 1e-9:
            yield f"the grid {limit} has no whole number of steps"
            return
    ids = [row["id"] for row in results]
    if len(ids) != len(set(ids)):
        yield "an expected result has the id of another"
    for row in results:
        ranges = [row[key] for key in ("wavelength_nm", "angle_deg") if isinstance(row[key], dict)]
        if any(part["min"] >= part["max"] for part in ranges):
            yield f"{row['id']}: a range is empty"
        if bool(ranges) == (row["statistic"] == "at"):
            yield f"{row['id']}: statistic {row['statistic']} does not fit its wavelengths and angles"
        nm = row["wavelength_nm"]
        low, high = (nm["min"], nm["max"]) if isinstance(nm, dict) else (nm, nm)
        if low < waves["min"] or high > waves["max"]:
            yield f"{row['id']}: outside the wavelengths of the response"

    source = folder.parent / "source.md"
    if not source.exists():
        yield "no source.md in the folder above"
    elif header(source.read_text(encoding="utf-8")).get("source") != data["source"]["document"]:
        yield "the source differs from the one in source.md"

    response = folder / "response.csv"
    if not response.exists():
        yield "no response.csv"
    else:
        problems = list(table_problems(response, "response.table.json"))
        yield from problems
        if not problems:
            rows = read_table(response)
            found = [(row["side"], float(row["nm"]), float(row["degrees"])) for row in rows]
            if found != [
                (side, nm, angle) for side in ("front", "back") for nm in grid(waves) for angle in grid(limits[1])
            ]:
                yield "response.csv does not have the rows that coating.json announces"
            if any(float(row["R" + p]) + float(row["T" + p]) > 1.00001 for row in rows for p in "sp"):
                yield "response.csv: more light comes out than goes in"

    page = folder / "coating.md"
    if not page.exists() or page.read_text(encoding="utf-8") != markdown(data):
        yield "coating.md is not what coating.json says. Run python tools/coating_format.py --write"


def material_problems():
    folder = COATINGS / "materials"
    try:
        data = load(folder / "materials.json")
    except ValueError as error:
        yield f"materials.json: {error}"
        return
    problems = list(schema_problems(data, "materials-1.schema.json"))
    if problems:
        yield from problems
        return
    if {file.stem for file in folder.glob("*.csv")} != set(data["materials"]):
        yield "materials.json does not list the files that are there"
        return
    for name, entry in data["materials"].items():
        if entry["file"] != f"{name}.csv":
            yield f"{name}: the file has another name"
            continue
        problems = list(table_problems(folder / entry["file"], "material.table.json"))
        yield from problems
        if problems:
            continue
        rows = read_table(folder / entry["file"])
        nm = [float(row["nm"]) for row in rows]
        if nm != sorted(nm) or [nm[0], nm[-1]] != [entry["wavelength_nm"]["min"], entry["wavelength_nm"]["max"]]:
            yield f"{name}: the wavelengths are not in order or not those of materials.json"
        if "scaling" in entry:
            at, index = entry["scaling"]["at_nm"], entry["scaling"]["index"]
            right = next(i for i, wave in enumerate(nm) if wave >= at)
            left = max(right - 1, 0)
            part = 0 if nm[right] == nm[left] else (at - nm[left]) / (nm[right] - nm[left])
            found = float(rows[left]["n"]) * (1 - part) + float(rows[right]["n"]) * part
            if abs(found - index) > 0.0005:
                yield f"{name}: n is {found:.4f} at {at} nm, not {index}"


def all_problems():
    problems = [f"coatings/materials: {problem}" for problem in material_problems()]
    if not problems:  # the coatings need them
        problems += [f"coatings/{coating_path(file)}: {p}" for file in coating_files() for p in coating_problems(file)]
    without = {page.parent for page in COATINGS.rglob("coating.md")} - {file.parent for file in coating_files()}
    problems += [f"{folder.relative_to(ROOT)}: a coating.md without a coating.json" for folder in sorted(without)]
    return problems


# --- The page for people ---------------------------------------------------------------------


def medium(entry):
    if "material" in entry:
        return entry["material"]
    return f"{entry['index']}" + (f" + {entry['extinction']}i" if entry.get("extinction") else "")


def span(value, unit=""):
    return (f"{value['min']} to {value['max']}" if isinstance(value, dict) else f"{value}") + unit


def table(columns, rows):
    lines = ["| " + " | ".join(columns) + " |", "|" + "---|" * len(columns)]
    return "\n".join(lines + ["| " + " | ".join(str(cell).replace("|", "\\|") for cell in row) + " |" for row in rows])


def markdown(data):
    waves, angles = data["response"]["wavelength_nm"], data["response"]["angle_deg"]
    results = [
        [
            row["id"],
            row["quantity"].replace("_", " "),
            row["statistic"],
            span(row["wavelength_nm"]),
            span(row["angle_deg"]),
            row["polarization"].replace("_", " "),
            medium(row["substrate"]) if "substrate" in row else "",
            f"{row['comparison'].replace('_', ' ')} {row['value']} {'%' if row['unit'] == 'percent' else 'deg'}",
            row["tolerance"],
            row["evidence"],
            row["where"],
        ]
        for row in data["expected_results"]
    ]
    columns = ["id", "quantity", "over", "nm", "degrees", "light", "other substrate", "source says", "tolerance"]
    columns += ["evidence", "where"]
    layers = [
        [i, layer["substance"], medium(layer), layer["thickness_nm"], layer["printed"]]
        for i, layer in enumerate(data["layers"], 1)
    ]
    facts = {
        "coating": data["id"],
        "source": f"{data['source']['document']}, {data['source']['example']}",
        "type": data["type"],
        "layers": len(layers),
        "light comes from": "air" if data["incident_medium"] == {"index": 1} else medium(data["incident_medium"]),
        "substrate": medium(data["substrate"]),
        "response": f"{waves['min']} to {waves['max']} nm in steps of {waves['step']} nm, "
        f"{angles['min']} to {angles['max']} degrees in steps of {angles['step']}, both sides",
        "confidence": data["confidence"]["level"],
        "read by": data["read_by"],
    }

    def text(words):
        return textwrap.fill(words, 108, break_long_words=False, break_on_hyphens=False)

    parts = [
        f"# {data['title']}",
        "<!-- Written by tools/coating_format.py from coating.json. Change that file, not this one. -->",
        "\n".join(f"- {key}: {value}" for key, value in facts.items()),
        "Data: [coating.json](coating.json), [response.csv](response.csv)",
        "## Description",
        text(data["description"]),
        "## Layers",
        "From the side the light comes from to the substrate.",
        table(["layer", "substance", "material or index", "thickness (nm)", "printed in the source"], layers),
        "## Materials",
        text(data["material_notes"]),
        "## Expected results",
        table(columns, results) if results else "None: the source prints no value to compare with.",
        "## Confidence",
        text(f"{data['confidence']['level'].capitalize()}. {data['confidence']['reason']}"),
    ]
    if data["notes"]:
        parts += ["## Notes", *map(text, data["notes"])]
    return "\n\n".join(parts) + "\n"


def main():
    if "--write" in sys.argv[1:]:
        for file in coating_files():
            (file.parent / "coating.md").write_text(markdown(load(file)), encoding="utf-8")
    problems = all_problems()
    print("\n".join(problems) or f"{len(coating_files())} coatings, no problems")
    return bool(problems)


if __name__ == "__main__":
    sys.exit(main())
