"""Zoom lens, 10 elements, 5.2 to 38.39 mm, f/2.9 to 3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d10, d13, d18, d20
    1: (1.0, 17.552, 6.538, 18.485, -7.998623),
    2: (9.816, 8.737, 3.446, 13.577, 0.000861),
    3: (16.265, 2.287, 3.608, 13.416, 0.001574),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.2016586457, 0.0002285233617, -8.131216416e-05, 5.630240565e-06, -2.01957175e-07),
    13: (0.000195613, 0.0003194483082, -7.94629013e-05, 5.23042626e-06, -1.812197872e-07),
    17: (-0.3073216284, 0.001446991682, 1.206702688e-05, 1.984995699e-06, 8.814154965e-08),
    18: (-1.6025427553, 0.001746853975, 1.40510553e-05, 1.877577002e-06, 2.630426744e-07),
}  # fmt: skip


def rows(d5, d10, d13, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (54.1449, 0.95, 1.84666),  # 1
        (21.6922, 4.43, 1.48749),
        (-118.7829, 0.1, None),
        (21.7934, 2.96, 1.83481),
        (117.1507, d5, None),  # 5
        (-158.217, 0.75, 1.883),
        (5.969, 2.20175, None),
        (-17.2038, 0.71, 1.51742),
        (6.7018, 2.5, 1.84666),
        (36.2107, d10, None),  # 10
        (INF, 0.5, None),
        (13.3022, 1.35, 1.50869),
        (INF, d13, None),
        (8.3216, 1.25, 1.84666),
        (4.9922, 2.7, 1.48749),  # 15
        (-93.6505, 2.0, None),
        (17.8569, 1.48, 1.50869),
        (96.7902, d18, None),
        (INF, 1.05, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6741399B2/embodiment-2")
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
