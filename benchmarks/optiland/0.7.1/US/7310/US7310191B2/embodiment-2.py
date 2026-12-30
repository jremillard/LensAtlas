"""Zoom lens, 7 elements, 4.83 to 16.5 mm, f/2.99 to 5.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (16.24, 2.7, 4.39),
    2: (6.86, 7.9, 3.93),
    3: (1.68, 17.3, 2.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.7285, 0.0001632, -1.177e-05, 3.548e-07, -1.538e-09, 0.0),
    4: (0.0, -0.0001619, 7.984e-06, -2.917e-07, 2.109e-09, 0.0),
    6: (-0.1425, -0.0004078, 1.138e-05, -7.29e-06, 7.546e-07, 0.0),
    14: (0.0, 0.0002119, -1.102e-05, 1.904e-07, 1.254e-08, -4.126e-10),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (97.238, 1.3, 1.878),  # 1
        (6.116, 2.181, None),
        (15.696, 1.778, 1.996),
        (62.842, d4, None),
        (INF, 0.3, None),  # 5
        (4.711, 1.5, 1.804),
        (20.93, 0.3, None),
        (8.092, 0.8, 1.697),
        (52.433, 0.4, 1.805),
        (3.521, 0.419, None),  # 10
        (24.775, 0.993, 1.697),
        (-24.775, d12, None),
        (33.551, 1.438, 1.518),
        (-15.27, d14, None),
        (INF, 0.9, 1.517),  # 15
        (INF, 0.87, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7310191B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
