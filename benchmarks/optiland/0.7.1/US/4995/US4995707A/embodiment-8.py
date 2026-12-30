"""Zoom lens, 6 elements, 10 to 40 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d4, d6, d8, d13
    1: (3.024, 7.992, 23.402, 25.838882),
    2: (19.876, 7.252, 7.291, 25.838801),
    3: (30.578, 3.302, 0.539, 25.838788),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -9.4663e-05, 2.8317e-07, -2.8664e-10, -9.6758e-11),
    11: (0.0, 0.0, 0.0, 8.9389e-08, -2.3646e-09),
    13: (0.0, 0.00023731, 1.2365e-06, -5.5734e-10, 5.4788e-10),
}  # fmt: skip


def rows(d4, d6, d8, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (36.241, 2.0, 1.80518),  # 1
        (23.3432, 2.2666, None),
        (25.9015, 9.7002, 1.60729),
        (-104.5797, d4, None),
        (-20.3714, 0.6877, 1.863),  # 5
        (16.718, d6, None),
        (-38.474, 2.3071, 1.84666),
        (-17.0188, d8, None),
        (INF, 9.3104, None),
        (-7.4873, 0.7766, 1.84666),  # 10
        (-14.0521, 0.5499, None),
        (29.33, 4.2147, 1.60311),
        (-8.6399, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4995707A/embodiment-8")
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
