"""Zoom lens, 7 elements, 5.91 to 11.83 mm, f/2.57 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d13, d15, d17
    1: (6.4, 3.73, 0.8, 0.599264),
    2: (4.51, 1.96, 4.47, 0.583101),
    3: (0.5, 0.64, 9.8, 0.602495),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.53416, -6.35417e-05, 5.63914e-08, 3.57834e-07, -3.1739e-08),
    12: (-3.3713, -0.00145081, -0.000648134, 5.78733e-05, -2.293e-05),
    13: (1.75909, 0.0012936, -0.000563191, 4.14608e-05, -1.20433e-05),
    15: (2.69325, -0.0024933, -0.000268396, 7.85789e-05, -1.02456e-05),
}  # fmt: skip


def rows(d5, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (15.692, 0.8, 1.696797),  # 1
        (5.961, 2.5, None),
        (INF, 7.5, 1.49171),
        (INF, 1.0, 1.49171),
        (-11.8, d5, None),  # 5
        (INF, 0.7, None),
        (4.465, 1.7, 1.51633),
        (6.154, 0.15, None),
        (21.445, 1.7, 1.719995),
        (11.791, 0.6, 1.84666),  # 10
        (6.475, 0.4, None),
        (5.672, 1.7, 1.583126),
        (-5.766, d13, None),
        (53.004, 0.8, 1.806098),
        (5.515, d15, None),  # 15
        (INF, 0.6, 1.806098),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7248418B2/example-7")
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
