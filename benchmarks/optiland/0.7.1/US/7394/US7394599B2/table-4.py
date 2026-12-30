"""Zoom projection lens, 15 elements, 15.91 to 30.83 mm, f/2.29 to 3.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d13, d25, d29
    1: (1.0, 25.38, 34.0, 0.5441816),
    2: (5.14, 9.38, 45.85, 0.5647265),
    3: (1.4, 1.1, 57.88, 0.5386613),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-121.542, 7.69843e-05, -4.46311e-07, 3.71972e-09, -1.83563e-11, 4.76628e-14),
    20: (-41.828, 1.96789e-05, 3.97458e-08, -1.00206e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d13, d25, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (129.31, 2.76, 1.48749),  # 1
        (-264.0, d2, None),
        (68.966, 2.0, 1.8047),
        (14.488, 5.1, None),
        (-32.15, 1.53, 1.835),  # 5
        (32.15, 7.49, 1.7552),
        (-32.15, 2.14, None),
        (-13.385, 3.0, 1.72),
        (-27.39, 0.2, None),
        (140.0, 4.14, 1.6779),  # 10
        (-28.152, 0.79, None),
        (-21.33, 1.95, 1.497),
        (-55.0, d13, None),
        (26.92, 5.68, 1.497),
        (-76.56, 0.24, None),  # 15
        (38.8, 2.68, 1.497),
        (103.1, 7.21, None),
        (-27.05, 1.0, 1.7995),
        (27.05, 4.56, 1.60602),
        (-82.636, 0.2, None),  # 20
        (50.5, 5.76, 1.67003),
        (-27.2, 0.2, None),
        (-91.55, 1.2, 1.835),
        (21.537, 8.06, 1.48749),
        (-28.64, d25, None),  # 25
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.63, None),
        (INF, 3.0, 1.48745),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7394599B2/table-4")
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
