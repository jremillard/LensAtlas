"""Projection zoom lens, 6 elements, 79.348 to 120 mm, f/4.8 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (90.97, 159.79, 9.990954),
    2: (44.53, 204.78, 9.975369),
    3: (93.47, 159.79, 10.02213),
    4: (51.21, 204.78, 10.02713),
}

ASPHERES = {  # surface: K, A4, A6
    11: (-37.212671, 4.2603526e-06, -2.1429823e-09),
    12: (0.0, 6.796929e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-42.085, 3.0, 1.7),  # 1
        (1582.532, 10.6, None),
        (-46.654, 6.38, 1.72825),
        (-36.406, d4, None),
        (66.399, 5.0, 1.7),  # 5
        (297.93, 16.86, None),
        (94.614, 2.5, 1.80518),
        (42.787, 8.0, None),
        (54.653, 9.0, 1.51633),
        (-330.606, d10, None),  # 10
        (74.31, 6.0, 1.49176),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5278698A/embodiment-20")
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
