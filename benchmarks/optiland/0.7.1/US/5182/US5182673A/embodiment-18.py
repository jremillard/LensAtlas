"""Zoom lens, 8 elements, 36.499 to 101.996 mm, f/2.87 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16
    1: (28.523, 7.274755),
    2: (11.184, 17.42505),
    3: (0.8, 34.41487),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.876639, -1.35499e-05, -2.79592e-07, 9.6254e-10, -1.73627e-11),
    15: (-0.83181, -1.30114e-05, -1.11523e-08, -2.80004e-10, -7.01864e-14),
}  # fmt: skip


def rows(d4, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-89.691, 0.8, 1.883),  # 1
        (30.634, 1.138, None),
        (32.793, 4.196, 1.80518),
        (274.523, d4, None),
        (16.964, 10.565, 1.497),  # 5
        (-26.742, 0.8, 1.883),
        (-42.109, 0.8, None),
        (INF, 0.8, None),
        (25.025, 3.458, 1.50378),
        (-28.988, 0.8, 1.883),  # 10
        (51.825, 7.049, None),
        (INF, 14.911, None),
        (-289.068, 2.44, 1.84666),
        (-51.411, 5.86, None),
        (-11.477, 0.8, 1.497),  # 15
        (-68.109, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-18")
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
