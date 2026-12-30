"""Zoom lens, 11 elements, 1 to 9.75 mm, f/1.85 to 2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d17, d22
    1: (0.14, 2.65, 1.34, 0.2589692),
    2: (2.06, 0.73, 0.52, 1.088707),
    3: (2.6, 0.19, 1.36, 0.2785681),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-3.068, 0.06133, -0.01048, -0.004205, 0.002343),
    17: (-59.48, 0.07172, -0.05099, 0.005965, 0.0),
    18: (-4.437, 0.03052, -0.006496, 0.009474, -0.001915),
}  # fmt: skip


def rows(d5, d10, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (12.404, 0.18, 1.84666),  # 1
        (4.052, 1.21, 1.71299),
        (-17.341, 0.04, None),
        (3.15, 0.6, 1.77249),
        (6.789, d5, None),  # 5
        (4.605, 0.14, 1.88299),
        (1.042, 0.54, None),
        (-1.239, 0.12, 1.71299),
        (1.474, 0.44, 1.84666),
        (-10.154, d10, None),  # 10
        (INF, 0.33, None),
        (1.589, 0.86, 1.6691),
        (-20.729, 0.04, None),
        (2.119, 0.14, 1.84666),
        (1.189, 0.21, None),  # 15
        (2.082, 0.4, 1.58312),
        (4.282, d17, None),
        (2.376, 0.64, 1.58312),
        (-1.744, 0.12, 1.84666),
        (-3.655, 0.71, None),  # 20
        (INF, 0.88, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6473231B2/example-1")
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
