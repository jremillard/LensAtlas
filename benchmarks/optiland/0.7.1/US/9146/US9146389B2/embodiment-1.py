"""Zoom lens, 8 elements, 3.38 to 8.34 mm, f/1.255 to 2.372. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.17  # no value depends on it

POSITIONS = {  # d5, d8, d17, d20
    1: (7.423, 8.131, 5.775, 0.021088),
    2: (2.378, 0.601, 13.305, -0.005091),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -3.12e-05, -9.26e-07, 2.36e-08, -4.59e-10),
    10: (0.0, 0.000273, 1.26e-06, 0.0, 0.0),
    16: (0.0, 0.000147, -2.93e-06, 1.46e-07, 0.0),
    17: (0.0, 0.000484, -6.55e-06, 2.87e-07, 0.0),
}  # fmt: skip


def rows(d5, d8, d17, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (38.044, 0.75, 1.910822),  # 1
        (6.876, 6.98, None),
        (-19.67, 0.89, 1.6131),
        (11.335, 2.12, 1.945945),
        (49.006, d5, None),  # 5
        (INF, 0.0, None),
        (INF, 0.145, 1.523),
        (INF, d8, None),
        (9.485, 3.13, 1.618806),
        (134.619, 0.15, None),  # 10
        (15.933, 4.18, 1.496997),
        (-15.933, 0.2, None),
        (INF, 0.75, 1.737999),
        (5.231, 3.77, 1.496997),
        (33.001, 0.49, None),  # 15
        (9.014, 3.37, 1.618806),
        (33.357, d17, None),
        (INF, 0.4, 1.51633),
        (INF, 0.125, None),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9146389B2/embodiment-1")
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
print(json.dumps(out))
