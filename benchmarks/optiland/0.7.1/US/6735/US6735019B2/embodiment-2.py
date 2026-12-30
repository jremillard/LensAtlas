"""Eyepiece, 5 elements, 20 to 10.15 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.51  # no value depends on it

POSITIONS = {  # d2, d4, d6, d9
    1: (12.75, 11.31, 13.9, 14.0),
    2: (8.56, 21.83, 7.58, 12.0),
    3: (6.58, 29.21, 2.18, 12.0),
}

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, -5.8304e-05, 2.0668e-07),
}  # fmt: skip


def rows(d2, d4, d6, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (19.17, 11.25, 1.51633),  # 1
        (15.336, d2, None),
        (-28.452, 3.07, 1.51633),
        (21.343, d4, None),
        (19.781, 8.36, 1.49176),  # 5
        (-23.004, d6, None),
        (16.218, 8.31, 1.51633),
        (-13.202, 1.92, 1.78472),
        (-42.941, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6735019B2/embodiment-2")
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
