"""Wide-angle lens, 8 elements, 15.45 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.77  # no value depends on it

POSITIONS = {  # object distance, d9, d14
    1: (INF, 3.58, 36.82),
    2: (100.4, 3.06, 39.28),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.0, 4.5031e-06, -1.3514e-08, 2.084e-11),
}  # fmt: skip


def rows(d9, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (61.956, 1.8, 1.804),  # 1
        (14.683, 5.19, None),
        (34.196, 3.71, 1.72825),
        (151.703, 8.76, None),
        (20.983, 1.5, 1.83481),  # 5
        (7.368, 2.64, None),
        (12.276, 5.57, 1.68893),
        (-7.794, 1.2, 1.804),
        (-153.334, d9, None),
        (-36.275, 1.26, 1.80518),  # 10
        (17.436, 4.09, 1.497),
        (-9.777, 0.5, None),
        (124.043, 2.26, 1.48749),
        (-20.178, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7843651B2/embodiment-8")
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
