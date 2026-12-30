"""Zoom lens, 7 elements, 29.04 to 101.71 mm, f/4.6 to 8.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d13, d15
    1: (0.5, 3.21, 11.39, 6.02353),
    2: (6.31, 11.54, 5.41, 24.780841),
    3: (12.27, 15.71, 2.5, 49.151304),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-3.14288, 1.17682e-05, 3.32391e-07, 6.56194e-09, -6.6357e-11),
    14: (-0.449468, 0.000116632, 3.72619e-07, -4.7683e-09, 1.97521e-11),
}  # fmt: skip


def rows(d4, d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (118.562, 3.42, 1.48749),  # 1
        (-35.582, 0.1, None),
        (-35.382, 1.2, 1.846659),
        (-241.351, d4, None),
        (14.641, 2.57, 1.728249),  # 5
        (22.889, d6, None),
        (INF, 2.0, None),
        (-10.256, 1.02, 1.834),
        (-17.855, 0.45, None),
        (35.556, 3.64, 1.51633),  # 10
        (-16.823, 0.1, None),
        (-51.32, 2.88, 1.583126),
        (-15.32, d13, None),
        (-10.856, 2.0, 1.743198),
        (-183.856, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5587840A/example-1")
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
