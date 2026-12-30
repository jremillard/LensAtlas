"""Zoom lens, 12 elements, 48.49 to 62.09 mm, f/1.8 to 2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13, d21, d25
    1: (13.86, 16.02, 11.57, 1.17, 10.267888),
    2: (7.47, 19.89, 9.89, 5.37, 10.276396),
    3: (1.07, 25.11, 6.37, 10.06, 10.300301),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.37098e-05, 7.42675e-07, 1.24597e-10, -3.82186e-14, 3.45419e-17),
}  # fmt: skip


def rows(d6, d11, d13, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (91.048, 3.0, 1.49171),  # 1
        (40.963, 41.57, None),
        (-58.491, 2.17, 1.51633),
        (73.353, 3.07, None),
        (94.672, 5.11, 1.80518),  # 5
        (-1340.3, d6, None),
        (100.727, 6.47, 1.6968),
        (-124.59, 15.7, None),
        (110.11, 9.17, 1.7859),
        (-39.981, 1.73, 1.84666),  # 10
        (-915.595, d11, None),
        (-49.791, 1.73, 1.51633),
        (83.476, d13, None),
        (-358.775, 2.0, 1.60342),
        (301.027, 1.36, None),  # 15
        (-587.212, 9.49, 1.6968),
        (-37.299, 2.73, None),
        (-37.211, 2.6, 1.80518),
        (-62.204, 3.64, None),
        (1732.58, 5.26, 1.65844),  # 20
        (-135.635, d21, None),
        (97.871, 8.27, 1.63854),
        (-303.902, 14.0, None),
        (INF, 45.0, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6285509B1/example-7")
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
