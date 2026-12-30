"""Zoom lens, 16 elements, 18.6 to 241.2 mm, f/3.6 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d13, d16, d19, d24, d30
    1: (1.71, 24.63, 0.01, 1.94, 11.83, 38.141745),
    2: (27.19, 13.03, 2.04, 6.16, 7.62, 54.92063),
    3: (59.22, 1.48, 2.61, 8.51, 5.26, 70.837655),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-80.993, 2.4719e-05, -1.0459e-07, 6.828e-10, -2.8156e-12, 7.291e-15),
    20: (57.359, 9.7457e-06, 4.0645e-08, 0.0, 0.0, 0.0),
    26: (-1.7203, -2.7024e-05, -2.4741e-08, -1.286e-09, 1.7637e-11, -9.3308e-14),
}  # fmt: skip


def rows(d5, d13, d16, d19, d24, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (111.64, 1.4, 1.834),  # 1
        (54.95, 8.31, 1.497),
        (-452.07, 0.12, None),
        (51.3, 5.99, 1.497),
        (341.22, d5, None),  # 5
        (78.63, 1.2, 1.772),
        (13.7, 5.72, None),
        (-39.93, 1.0, 1.883),
        (38.69, 0.15, None),
        (24.28, 4.31, 1.847),  # 10
        (-27.63, 0.86, None),
        (-18.41, 1.0, 1.804),
        (290.28, d13, None),
        (INF, 1.59, None),
        (35.84, 3.31, 1.487),  # 15
        (-26.24, d16, None),
        (24.78, 4.31, 1.497),
        (-17.9, 0.9, 1.805),
        (-90.16, d19, None),
        (-95.34, 2.94, 1.805),  # 20
        (-14.68, 0.8, 1.713),
        (239.21, 0.67, None),
        (-48.15, 1.2, 1.835),
        (80.42, d24, None),
        (44.06, 5.13, 1.487),  # 25
        (-21.19, 0.2, None),
        (129.67, 3.72, 1.487),
        (-29.9, 1.13, None),
        (-17.06, 1.63, 1.834),
        (-45.97, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7532412B2/example-2")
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
