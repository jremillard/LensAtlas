"""US8331035B2/example-1: zoom lens, 13 elements, 40.83 to 146.88 mm, f/4.08 to 5.71. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d21, d24
    1: (40.83, 4.08, 0.9, 18.58, 13.14, 17.31),
    2: (77.45, 4.39, 34.28, 6.32, 13.5, 19.89),
    3: (146.88, 5.71, 54.07, 3.4, 2.55, 46.72),
}


def rows(d3, d9, d21, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (63.709, 5.5, (1.48749, 70.23)),  # 1
        (-109.414, 2.1, (1.84666, 23.78)),
        (-222.855, d3, None),
        (60.135, 1.0, (1.63854, 55.38)),
        (15.437, 2.57, None),  # 5
        (16.558, 1.91, (1.84666, 23.78)),
        (24.721, 2.31, None),
        (-38.326, 1.0, (1.651, 56.16)),
        (372.592, d9, None),
        (INF, 1.5, None),  # 10: stop
        (39.609, 2.26, (1.51633, 64.14)),
        (-97.377, 0.15, None),
        (23.841, 3.45, (1.497, 81.54)),
        (-44.087, 1.0, (1.91082, 35.25)),
        (236.915, 11.18, None),  # 15
        (39.347, 1.09, (1.801, 34.97)),
        (19.431, 2.19, None),
        (-482.622, 1.95, (1.48749, 70.23)),
        (-31.546, 0.15, None),
        (21.469, 2.53, (1.60311, 60.64)),  # 20
        (131.413, d21, None),
        (-98.879, 0.7, (1.63387, 23.38)),
        (-38.873, 1.0, (1.51633, 64.14)),
        (25.822, d24, None),
        (INF, 4.7, (1.51633, 64.14)),  # 25
        (INF, 1.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8331035B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
