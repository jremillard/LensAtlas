"""Zoom lens, 8 elements, 100 to 197.96 mm. Optiland 0.7.1.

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

POSITIONS = {  # d6, d16
    1: (128.95, 148.630686),
    2: (82.92, 165.34533),
    3: (4.71, 221.573492),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -1.3384e-07, -1.8639e-11, 1.0415e-15, -6.8079e-19),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (317.98, 11.42, 1.6223),  # 1
        (87.31, 26.79, None),
        (324.16, 11.42, 1.49171),
        (86.76, 24.34, None),
        (117.66, 14.14, 1.69895),  # 5
        (256.8, d6, None),
        (203.13, 9.68, 1.60311),
        (-985.77, 0.61, None),
        (84.69, 12.01, 1.51633),
        (327.99, 11.84, None),  # 10
        (94.55, 11.4, 1.51633),
        (261.85, 4.13, None),
        (-273.51, 16.58, 1.80518),
        (75.58, 5.41, None),
        (611.89, 11.82, 1.6668),  # 15
        (-96.33, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4400064A/example-4")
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
