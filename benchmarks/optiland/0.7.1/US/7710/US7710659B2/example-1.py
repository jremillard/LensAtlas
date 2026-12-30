"""Zoom projection lens, 9 elements, focal length 1 to 1.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d3, d5, d8, d15, d19
    1: (0.893, 0.545, 0.294, 0.042, 0.2395083),
    2: (0.739, 0.249, 0.585, 0.243, 0.2298081),
    3: (0.672, 0.085, 0.736, 0.323, 0.2277636),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (0.0, -0.003525, 0.2307, -3.545, 14.62, -33.31, 40.18, -22.77, 3.131),
    9: (0.0, 0.0, 2.348, 0.0, -8.894, 0.0, 21.69, 0.0, -47.74),
    10: (0.0, 0.0, 2.517, 0.0, -6.427, 0.0, 9.7, 0.0, -17.79),
}  # fmt: skip


def rows(d3, d5, d8, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (6.633, 0.072, 1.58913),  # 1
        (0.917, 0.008, 1.52771),
        (0.807, d3, None),
        (1.412, 0.226, 1.834),
        (137.172, d5, None),  # 5
        (1.749, 0.142, 1.82),
        (106.407, 0.053, 1.65834),
        (1.931, d8, None),
        (-1.402, 0.08, 1.68893),
        (-2.783, 0.117, None),  # 10
        (-0.705, 0.058, 1.80517),
        (1.917, 0.323, 1.74657),
        (-1.111, 0.011, None),
        (41.675, 0.341, 1.497),
        (-1.238, d15, None),  # 15
        (3.588, 0.259, 1.81999),
        (-3.411, 0.2, None),
        (INF, 1.241, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7710659B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
