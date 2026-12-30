"""Wide-angle lens, 8 elements, 15.45 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.77  # no value depends on it

POSITIONS = {  # object distance, d10, d15
    1: (INF, 5.19, 37.49),
    2: (100.8, 4.57, 39.83),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-1.0, 2.64942e-05, 1.0204e-07, -6.9952e-10),
}  # fmt: skip


def rows(d10, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (32.044, 1.8, 1.804),  # 1
        (13.372, 0.18, 1.52972),
        (10.544, 7.16, None),
        (27.64, 3.18, 1.62004),
        (103.429, 6.11, None),  # 5
        (35.873, 1.5, 1.83481),
        (8.694, 2.78, None),
        (14.071, 4.78, 1.69895),
        (-8.787, 1.63, 1.804),
        (-48.476, d10, None),  # 10
        (-42.598, 1.31, 1.80518),
        (17.149, 3.51, 1.497),
        (-12.075, 0.76, None),
        (195.173, 1.93, 1.48749),
        (-17.739, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7843651B2/embodiment-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m"] = magnification(lens)
print(json.dumps(out))
