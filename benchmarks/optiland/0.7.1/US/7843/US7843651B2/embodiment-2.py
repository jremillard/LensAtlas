"""Wide-angle lens, 8 elements, 15.44 mm, f/4.1. Optiland 0.7.1.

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
    1: (INF, 3.81, 37.48),
    2: (100.8, 3.23, 39.83),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-1.0, 2.8912e-05, 5.0448e-08, -5.5809e-10),
}  # fmt: skip


def rows(d10, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (29.989, 1.8, 1.804),  # 1
        (13.73, 0.18, 1.52972),
        (10.799, 6.64, None),
        (38.129, 3.29, 1.62004),
        (126.23, 5.99, None),  # 5
        (26.788, 1.5, 1.83481),
        (8.372, 2.87, None),
        (12.947, 4.0, 1.69895),
        (-8.0, 2.56, 1.804),
        (-73.84, d10, None),  # 10
        (-34.945, 2.66, 1.80518),
        (17.287, 3.56, 1.497),
        (-11.406, 0.5, None),
        (89.976, 2.43, 1.48749),
        (-19.083, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7843651B2/embodiment-2")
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
