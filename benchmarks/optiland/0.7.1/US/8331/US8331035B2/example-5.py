"""US8331035B2/example-5: zoom lens, 13 elements, 40.84 to 146.87 mm, f/4.08 to 5.71. Optiland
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
    1: (40.84, 4.08, 0.9, 19.0, 14.26, 16.88),
    2: (77.46, 4.39, 35.42, 6.33, 13.71, 19.63),
    3: (146.87, 5.71, 55.07, 3.4, 2.21, 47.14),
}


def rows(d3, d9, d21, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (62.889, 5.5, (1.48749, 70.23)),  # 1
        (-108.347, 2.1, (1.84666, 23.78)),
        (-224.25, d3, None),
        (191.134, 1.0, (1.63854, 55.38)),
        (17.569, 3.56, None),  # 5
        (19.477, 2.26, (1.80518, 25.42)),
        (46.237, 1.35, None),
        (-85.64, 1.0, (1.65844, 50.88)),
        (48.262, d9, None),
        (INF, 1.5, None),  # 10: stop
        (35.11, 2.26, (1.51633, 64.14)),
        (-125.366, 0.15, None),
        (22.227, 3.55, (1.497, 81.54)),
        (-45.474, 1.0, (1.91082, 35.25)),
        (114.115, 9.07, None),  # 15
        (38.9, 0.93, (1.801, 34.97)),
        (19.453, 2.92, None),
        (132.785, 2.41, (1.48749, 70.23)),
        (-29.064, 0.15, None),
        (22.121, 2.08, (1.60311, 60.64)),  # 20
        (57.375, d21, None),
        (-112.103, 0.7, (1.634, 22.88)),
        (-40.75, 1.0, (1.51823, 58.9)),
        (25.508, d24, None),
        (INF, 4.7, (1.51633, 64.14)),  # 25
        (INF, 1.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8331035B2/example-5")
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
