"""US7872808B2/embodiment-3: zoom lens, 8 elements, 5.13 to 34.37 mm, f/2.88 to 5.37. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, d3, d7, d13, d15, d17
    1: (5.13, 2.88, 0.66, 22.84, 8.12, 1.3, 0.976998),
    2: (15.36, 4.06, 12.38, 6.68, 11.25, 4.81, 0.995853),
    3: (34.37, 5.37, 25.04, 1.5, 16.4, 7.38, 1.05068),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-14.8416, 3.0275e-06, -2.03458e-08, 2.50782e-10, -1.54032e-12),
    4: (0.0, 1.58639e-05, -9.08843e-07, -3.68035e-09, 5.08614e-12),
    5: (-0.107694, -2.55917e-04, 7.05217e-06, 3.60471e-08, -7.80864e-09),
    6: (0.0, -3.76209e-04, 5.73616e-06, 5.14023e-08, -1.63039e-09),
    7: (0.0, -3.67155e-04, 2.20449e-06, 7.67983e-08, -1.71934e-09),
    9: (0.381628, -6.15598e-04, -1.32764e-05, -5.92384e-07, 0.0),
    10: (-16.2077, 1.38585e-04, -1.38644e-06, 0.0, 0.0),
    14: (-6.17633, -3.39938e-04, -2.91859e-06, -1.2131e-08, -2.71496e-09),
    15: (0.0, -7.3284e-04, 2.24396e-06, -1.2451e-08, -2.64574e-09),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (160.365, 2.42, (1.8352, 53)),  # 1
        (-51.2, 0.05, (1.62524, 25.2)),
        (-101.718, d3, None),
        (53.35, 0.8, (2.1625, 34.8)),
        (6.669, 1.92, None),  # 5
        (11.071, 1.93, (2.2326, 16.9)),
        (18.885, d7, None),
        (INF, -0.6, None),  # 8: stop
        (5.993, 1.74, (1.56907, 71.3)),
        (-27.258, 0.1, None),  # 10
        (4.547, 1.03, (1.497, 81.5)),
        (6.0, 0.5, (1.84666, 23.8)),
        (3.454, d13, None),
        (14.374, 1.6, (1.864, 40.6)),
        (31.531, d15, None),  # 15
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7872808B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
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
