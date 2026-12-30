"""Zoom lens, 11 elements, 4.56 to 104.69 mm, f/3.05 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d18, d20, d22
    1: (0.3, 19.0, 4.85, 2.03, 5.63),
    2: (6.2, 11.68, 8.79, 6.78, 3.5),
    3: (14.2, 8.8, 11.46, 8.43, 2.11),
    4: (20.2, 4.21, 19.7, 7.87, 0.6),
    5: (26.0, 1.2, 18.95, 9.09, 1.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 0.000606, -2.51e-05, 5.71e-07, 0.0),
    10: (0.0, 0.000633, -3.6e-05, 1.39e-06, -1.91e-08),
    14: (0.0, -0.000269, 4.44e-06, -9.03e-07, -1.64e-08),
    15: (0.0, 0.000118, 6.27e-06, -1.41e-06, 0.0),
    19: (0.0, -7.75e-05, 1.52e-08, 7.45e-07, 0.0),
    21: (0.0, -9.48e-05, 3.26e-05, 5.71e-11, 0.0),
    22: (0.0, 1.03e-06, 4.46e-05, -1.72e-10, 0.0),
}  # fmt: skip


def rows(d6, d12, d18, d20, d22):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (46.119, 0.9, 1.90366),  # 1
        (25.36, 0.3, None),
        (29.319, 2.55, 1.497),
        (INF, 0.1, None),
        (21.488, 2.6, 1.59282),  # 5
        (154.577, d6, None),
        (31.089, 0.4, 1.883),
        (5.671, 3.2, None),
        (-7.867, 0.4, 1.76802),
        (79.913, 0.3, None),  # 10
        (18.811, 1.35, 1.94595),
        (-71.988, d12, None),
        (INF, 0.0, None),
        (7.104, 2.01, 1.58313),
        (-146.825, 1.56, None),  # 15
        (20.368, 0.4, 1.91082),
        (5.13, 2.55, 1.51633),
        (-12.636, d18, None),
        (-30.222, 0.6, 1.5254),
        (14.203, d20, None),  # 20
        (25.573, 2.0, 1.497),
        (-13.12, d22, None),
        (INF, 0.3, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 25
        (INF, 0.37, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8564711B2/example-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
