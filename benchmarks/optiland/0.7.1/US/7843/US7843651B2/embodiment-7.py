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
    1: (INF, 4.02, 37.5),
    2: (100.4, 3.43, 39.85),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.0, 3.3375e-05, 4.0119e-08, 5.0837e-11),
}  # fmt: skip


def rows(d9, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (31.772, 1.98, 1.804),  # 1
        (11.914, 6.86, None),
        (34.971, 3.25, 1.62004),
        (89.137, 6.56, None),
        (28.402, 1.68, 1.83481),  # 5
        (8.068, 2.25, None),
        (12.247, 4.3, 1.69895),
        (-8.245, 2.11, 1.804),
        (-57.332, d9, None),
        (-32.876, 2.82, 1.80518),  # 10
        (18.318, 3.58, 1.497),
        (-10.956, 0.5, None),
        (93.65, 1.91, 1.48749),
        (-20.253, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7843651B2/embodiment-7")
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
