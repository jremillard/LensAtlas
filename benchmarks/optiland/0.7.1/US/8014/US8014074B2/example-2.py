"""Viewfinder, 4 elements, 52.09 to 50.27 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9
    1: (2.72, 1.66),
    2: (0.7, 4.0),
    3: (4.68, 0.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (2.79002, 4.38192e-06, -1.98995e-08, -2.54909e-10, 1.13055e-12),
    8: (-0.794546, 1.98507e-05, -1.01573e-07, 5.32702e-12, 6.8269e-13),
    10: (0.90022, -4.2188e-05, -3.52646e-08, 3.6826e-11, -4.07149e-12),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (INF, 0.6, None),  # 1
        (INF, 1.0, 1.58306),
        (INF, 3.3, None),
        (INF, 83.25, 1.51633),
        (INF, 0.51, None),  # 5
        (-1074.933, 1.75, 1.58306),
        (58.939, d7, None),
        (27.128, 4.67, 1.5247),
        (-98.388, d9, None),
        (19.469, 5.0, 1.5247),  # 10
        (-77.618, 3.67, None),
        (-98.169, 2.01, 1.60342),
        (15.832, 22.0, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8014074B2/example-2")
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
