"""Zoom lens, 5 elements, 39.33 to 67.55 mm, f/4.65 to 7.98. Optiland 0.7.1.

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

POSITIONS = {  # d5, d9
    1: (12.603, 10.194353),
    2: (7.334, 22.590338),
    3: (3.311, 38.845953),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (44.760992, 5.9233e-05, -5.97725e-07, 3.25751e-08, -4.90799e-10),
    6: (-13967.5713069, 2.6458e-06, 1.38296e-06, -1.81813e-08, 1.09335e-10),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (30.8562, 2.0, 1.52542),  # 1
        (49.5774, 1.5, None),
        (-128.1934, 1.45, 1.60562),
        (11.219, 11.48, 1.51633),
        (-13.125, d5, None),  # 5
        (-326.3644, 2.0, 1.52542),
        (-67.7636, 6.76, None),
        (-11.2906, 1.5, 1.51633),
        (-122.4235, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5675440A/example-3")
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
