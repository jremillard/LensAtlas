"""Viewfinder, 4 elements, 52.1 to 50.27 mm. Optiland 0.7.1.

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
    1: (2.56, 1.55),
    2: (0.7, 4.01),
    3: (4.35, 0.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (2.57764, 1.28915e-06, -1.26118e-08, -2.55424e-10, 1.04289e-12),
    8: (-1.03529, 1.90417e-05, -1.04443e-07, 5.92133e-12, 6.92071e-13),
    10: (0.903262, -4.21397e-05, -3.83091e-08, -1.7595e-11, -3.99358e-12),
    12: (-9.33807, 1.88814e-07, 1.25533e-07, -5.13665e-10, -1.27776e-12),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (INF, 0.6, None),  # 1
        (INF, 1.0, 1.58306),
        (INF, 3.3, None),
        (INF, 83.25, 1.51633),
        (INF, 0.52, None),  # 5
        (-668.731, 1.75, 1.58306),
        (54.163, d7, None),
        (26.782, 4.68, 1.5247),
        (-91.305, d9, None),
        (19.444, 5.34, 1.5247),  # 10
        (-72.745, 3.6, None),
        (-57.942, 2.0, 1.49171),
        (13.758, 22.0, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8014074B2/example-1")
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
