"""Zoom projection lens, 12 elements, 16.76 to 24.74 mm, f/1.85 to 2.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.84  # no value depends on it

POSITIONS = {  # d8, d11, d13, d21, d26
    1: (34.91, 16.29, 1.68, 1.12, 13.50874),
    2: (4.45, 23.67, 5.33, 20.56, 13.49414),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.8653, 1.511e-05, -6.228e-08, 3.545e-10, -9.188e-13, 1.142e-15),
    4: (-4.329, 4.279e-05, -1.871e-07, 8.66e-10, -2.519e-12, 3.378e-15),
}  # fmt: skip


def rows(d8, d11, d13, d21, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (38.63, 2.2, 1.51633),  # 1
        (22.48, 6.32, None),
        (50.0, 3.5, 1.52996),
        (24.28, 11.66, None),
        (-29.44, 1.6, 1.60738),  # 5
        (54.58, 8.97, None),
        (-2051.09, 5.69, 1.834),
        (-44.89, d8, None),
        (54.01, 3.69, 1.72),
        (-1708.06, 21.79, None),  # 10
        (INF, d11, None),
        (61.33, 3.29, 1.48749),
        (-43.03, d13, None),
        (-34.47, 1.0, 1.834),
        (26.44, 5.27, 1.48749),  # 15
        (-25.66, 2.47, None),
        (-19.93, 1.1, 1.834),
        (116.35, 4.47, 1.48749),
        (-25.09, 3.79, None),
        (273.67, 6.24, 1.48749),  # 20
        (-26.29, d21, None),
        (64.01, 2.95, 1.80518),
        (-725.84, 2.0, None),
        (INF, 23.61, 1.51633),
        (INF, 18.0, 1.80518),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7426080B2/embodiment-4")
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
print(json.dumps(out))
