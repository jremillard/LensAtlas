"""Zoom lens, 10 elements, 3.76 to 74.1 mm, f/1.7 to 3.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.19  # no value depends on it

POSITIONS = {  # d5, d10, d13, d18, d20
    1: (0.698, 20.883, 10.803, 4.0, 4.53411),
    2: (16.462, 5.118, 5.497, 9.306, 4.506593),
    3: (20.567, 1.014, 12.043, 2.76, 4.541722),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.41242, -0.000116009, -3.17744e-09, -4.61887e-09, 7.78337e-11),
    14: (-16.27, 0.0, 0.0, 0.0, 0.0),
    15: (1.3788, 8.962e-05, -1.9339e-08, 2.1639e-08, 1.3534e-10),
}  # fmt: skip


def rows(d5, d10, d13, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (47.047, 1.0, 1.84666),  # 1
        (24.124, 5.45, 1.60311),
        (-115.16, 0.15, None),
        (20.415, 3.0, 1.62041),
        (51.876, d5, None),  # 5
        (45.627, 0.7, 1.8061),
        (6.608, 2.529, None),
        (-8.646, 0.7, 1.72),
        (6.283, 2.4, 1.80518),
        (92.981, d10, None),  # 10
        (INF, 0.85, None),
        (9.332, 2.9, 1.49176),
        (89.083, d13, None),
        (30.888, 1.5, 1.49176),
        (26.841, 0.5, None),  # 15
        (11.0, 0.7, 1.84666),
        (5.585, 3.1, 1.6968),
        (-37.41, d18, None),
        (INF, 2.16, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710932B2/embodiment-1")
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
