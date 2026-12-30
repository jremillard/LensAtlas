"""Zoom lens, 10 elements, 6.69 to 50.5 mm, f/1.41 to 2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d22
    1: (1.0, 13.67, 2.346, 1.97, 0.100293),
    2: (8.171, 6.499, 6.432, 5.055, 0.100171),
    3: (13.67, 1.0, 13.257, 3.73, 0.099565),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00015301, -6.7446e-07, -2.4058e-09),
    17: (0.0, -0.00018993, -1.2992e-06, 2.9264e-08),
}  # fmt: skip


def rows(d5, d10, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (59.4691, 1.0, 1.78472),  # 1
        (21.8328, 6.1, 1.6223),
        (-57.8586, 0.15, None),
        (21.2244, 3.4, 1.60311),
        (62.7365, d5, None),  # 5
        (423.1262, 0.9, 1.713),
        (9.8997, 2.1034, None),
        (-9.8497, 0.8, 1.713),
        (7.8847, 3.0, 1.84666),
        (34.1287, d10, None),  # 10
        (INF, 1.5, None),
        (10.3918, 4.5, 1.713),
        (-39.9378, 0.2, None),
        (10.2201, 3.5, 1.713),
        (-88.8859, 0.9773, 1.78472),  # 15
        (5.6142, d16, None),
        (8.7523, 4.2, 1.48749),
        (-30.6853, d18, None),
        (INF, 5.1, 1.54771),
        (INF, 1.21, None),  # 20
        (INF, 0.6, 1.48749),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5285317A/example-4")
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
