# Format of the coating files

```
coatings/US/8693/US8693089B2/source.md               the source: number, owner, link, rights
coatings/US/8693/US8693089B2/text.md                 its text, if it may be copied
coatings/US/8693/US8693089B2/table-1/coating.json    the coating: change this file
coatings/US/8693/US8693089B2/table-1/response.csv    what it does to light, calculated from coating.json
coatings/US/8693/US8693089B2/table-1/coating.md      the same for people, written from coating.json
coatings/materials/materials.json, NAME.csv          index of the materials by wavelength
coatings/schema/                                     the exact definition of all of these
```

Only `coating.json` is written by hand. The other two follow from it, and the checks fail if they don't.

## Schemas

| file | defined by | kind of schema |
|---|---|---|
| `coating.json` | [coating-1.schema.json](schema/coating-1.schema.json) | JSON Schema 2020-12 |
| `materials.json` | [materials-1.schema.json](schema/materials-1.schema.json) | JSON Schema 2020-12 |
| `response.csv` | [response.table.json](schema/response.table.json) | Table Schema |
| `materials/NAME.csv` | [material.table.json](schema/material.table.json) | Table Schema |

They describe every key and column, with its unit. Unknown keys are not allowed. The `1` in the name is
the version. New optional keys raise `schema_version` to 1.1 and so on. A change that breaks readers gets a new file with a `2`.

## What a program needs

Either `response.csv`, or the `layers` of `coating.json` with the material tables. Both give the same result.

- `layers` go from `incident_medium` (usually air) to `substrate` (usually glass). Repeated groups are written out.
- A layer, medium or substrate has either a `material` or a fixed `index`, with an optional `extinction`.
- `materials` gives the path of each table, relative to the folder of `coating.json`. Interpolate linearly.
- `response.conventions` says how phases, polarization and angles are counted. It is the same in all files.
- `response.csv` has a row for every side, wavelength and angle. `front` is light from the incident medium,
  `back` light from the substrate. Only the coated surface counts, not the back of a plate. At total
  reflection the transmitted light is 0, and so is its phase.
- **Phases in a ray tracer:** the phases count from the first layer to the last. A ray tracer usually follows the
  ray through the air right up to the glass, so it would count the space of the layers twice. Subtract
  360 degrees x (total thickness of the layers) x cos(angle in air) / wavelength from the transmission phases, and twice
  that from the reflection phases on the air side. Otherwise the wavefront of a coated lens is wrong. The
  powers are not affected.
- `expected_results` are the values that the source prints or plots. A program can test itself with them.

This reads a coating with nothing but Python's standard library:

```python
import csv, json
from pathlib import Path

folder = Path("coatings/US/8693/US8693089B2/table-1")
coating = json.loads((folder / "coating.json").read_text(encoding="utf-8"))
for layer in coating["layers"]:
    if "material" in layer:
        path = folder / coating["materials"][layer["material"]]
        rows = csv.DictReader(line for line in open(path) if not line.startswith("#"))
        print(layer["thickness_nm"], "nm,", len(list(rows)), "wavelengths of", layer["substance"])
    else:
        print(layer["thickness_nm"], "nm of index", layer["index"])
```

## Writing a coating

- **Thickness** is the real one in nm. Patents often print it as a part of the wavelength. Then it is that
  part x wavelength / index. `printed` keeps what the source says.
- **Index**: many sources print one per material. It is taken at the design wavelength. The change with color comes from
  a measured film of the same material, multiplied by a constant to go through the printed index.
- **Tolerance** says how far off still counts as a match: for a plot, how well it can be read. It is not widened to
  make a value pass. A value that misses stays, and `confidence` or `notes` say why.
- **Confidence** is high, medium or low, with the reason.

## Checks

```
python tools/coatings.py --write         # response.csv, and the comparison with the printed values
python tools/coating_format.py --write   # coating.md
python tools/check_format.py             # the format of all lenses and coatings
```

They need `jsonschema`, and the first one `numpy`.
