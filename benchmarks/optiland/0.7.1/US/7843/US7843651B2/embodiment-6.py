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
    1: (INF, 3.61, 36.82),
    2: (102.4, 3.04, 39.25),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-1.0, 5.0565e-06, -4.068e-08, 1.373e-12),
}  # fmt: skip


def rows(d10, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (44.992, 1.8, 1.804),  # 1
        (16.57, 0.3, 1.52972),
        (13.219, 9.93, None),
        (47.979, 3.09, 1.69895),
        (-300.0, 4.78, None),  # 5
        (28.417, 1.5, 1.804),
        (7.561, 2.18, None),
        (11.592, 5.84, 1.68893),
        (-8.378, 1.2, 1.804),
        (-141.137, d10, None),  # 10
        (-33.296, 1.2, 1.80518),
        (17.252, 4.2, 1.497),
        (-10.47, 0.5, None),
        (175.318, 2.36, 1.48749),
        (-17.054, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7843651B2/embodiment-6")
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
