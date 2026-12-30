"""Zoom lens, 7 elements, 6.95 to 19.82 mm, f/2.8 to 4.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.35  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15, d17
    1: (17.74, 5.32, 1.71, 2.5, 1.108661),
    2: (7.55, 4.84, 7.79, 1.89, 1.109114),
    3: (1.74, 4.17, 16.83, 0.98, 1.116943),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000187155, -1.36192e-06, -1.06179e-08, -1.63504e-09),
    6: (0.0, -0.000130067, -4.70732e-06, 6.20192e-07, -3.33052e-08),
    14: (0.0, -0.000241553, 5.8419e-06, -2.57982e-07, 3.30841e-09),
}  # fmt: skip


def rows(d4, d11, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (102.24, 1.94, 1.7433),  # 1
        (7.383, 2.36, None),
        (11.094, 1.51, 1.92286),
        (16.307, d4, None),
        (INF, 0.34, None),  # 5
        (8.692, 1.57, 1.7433),
        (444.882, 0.23, None),
        (9.774, 1.39, 1.834807),
        (-355.94, 0.47, None),
        (-67.413, 0.91, 1.84666),  # 10
        (5.601, d11, None),
        (23.667, 2.18, 1.804),
        (-88.791, d13, None),
        (14.655, 1.66, 1.583126),
        (79.8, d15, None),  # 15
        (INF, 3.42, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6888683B2/example-8")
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
