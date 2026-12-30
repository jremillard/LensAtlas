"""Zoom lens, 13 elements, 4.88 to 119.58 mm, f/1.67 to 3.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d14, d19, d25
    1: (0.85, 25.89, 8.06, 9.96),
    2: (25.44, 1.3, 17.45, 0.57),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (0.262517, -0.0048378036, 0.00065596494, 3.586742e-05, -6.3866582e-07, -1.5635587e-06, -5.2035323e-07, -5.7309129e-08, 2.3057055e-08),
    14: (0.1690145, -0.0046529731, 0.00028959743, 3.9520978e-05, -8.4174638e-07, -1.506827e-06, -5.0298014e-07, -8.0637828e-08, 2.1977338e-08),
    17: (0.0049383, -2.4998161e-05, 0.000139622, -6.9975327e-06, 3.2533518e-07, -1.7502351e-07, 4.6016663e-09, 1.1560018e-08, -1.2961096e-09),
}  # fmt: skip


def rows(d7, d14, d19, d25):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (64.0157, 1.3, 1.80518),  # 1
        (28.7356, 5.41, 1.60311),
        (116.6528, 0.1, None),
        (39.4451, 3.75, 1.497),
        (231.3814, 0.1, None),  # 5
        (28.4316, 3.6, 1.7725),
        (65.0678, d7, None),
        (40.7146, 0.6, 1.834),
        (5.4691, 3.1, None),
        (-37.625, 0.61, 1.92),  # 10
        (8.2605, 2.8, 1.92286),
        (-135.4964, 0.1, None),
        (28.5749, 0.9, 1.50957),
        (39.169, d14, None),
        (INF, 1.4, None),  # 15
        (10.4585, 3.2, 1.864),
        (47.1692, 0.25, None),
        (10.2, 0.6, 1.94595),
        (7.15, d19, None),
        (19.905, 2.75, 1.48749),  # 20
        (-15.0801, 0.6, None),
        (-11.0, 0.55, 1.92286),
        (-18.0786, 0.1, None),
        (-114.5816, 1.8, 1.60311),
        (-15.5281, d25, None),  # 25
        (INF, 1.61, 1.5168),
        (INF, 0.36, None),
        (INF, 0.32, 1.5168),
        (INF, 0.55, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9069155B2/example-5")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
