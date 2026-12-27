"""US8331035B2/example-4: zoom lens, 13 elements, 40.62 to 146.36 mm, f/4.08 to 5.71. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d4, d10, d22, d26
    1: (40.62, 4.08, 2.04, 17.62, 9.46, 15.51),
    2: (77.66, 4.39, 33.67, 5.12, 11.45, 20.42),
    3: (146.36, 5.71, 57.93, 1.0, 1.09, 45.12),
}


def rows(d4, d10, d22, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (77.785, 5.1, (1.48749, 70.23)),  # 1
        (-95.673, 1.65, None),
        (-91.63, 2.1, (1.80518, 25.42)),
        (-183.616, d4, None),
        (124.018, 1.21, (1.72916, 54.68)),  # 5
        (18.326, 1.31, None),
        (19.247, 2.13, (1.84666, 23.78)),
        (34.161, 2.04, None),
        (-33.35, 1.0, (1.713, 53.87)),
        (-210.033, d10, None),  # 10
        (INF, 1.5, None),  # 11: stop
        (42.697, 2.39, (1.51633, 64.14)),
        (-76.824, 0.14, None),
        (20.663, 3.72, (1.48749, 70.23)),
        (-50.841, 1.0, (1.90366, 31.32)),  # 15
        (-323.095, 8.54, None),
        (-48.67, 1.8, (1.834, 37.16)),
        (22.896, 2.22, None),
        (62.854, 2.64, (1.51633, 64.14)),
        (-31.114, 0.15, None),  # 20
        (28.683, 2.87, (1.60311, 60.64)),
        (-73.338, d22, None),
        (-28.784, 1.24, (1.648, 22)),
        (-20.986, 5.52, None),
        (-19.0, 1.0, (1.57099, 50.8)),  # 25
        (3214.295, d26, None),
        (INF, 4.7, (1.51633, 64.14)),
        (INF, 1.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8331035B2/example-4")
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
