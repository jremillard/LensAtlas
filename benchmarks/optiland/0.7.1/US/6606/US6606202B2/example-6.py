"""Zoom lens, 11 elements, 3.79 to 36.36 mm, f/1.85 to 2.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.19  # no value depends on it

POSITIONS = {  # d5, d10, d16, d19, d21
    1: (0.6, 10.45, 4.04, 2.92, 1.767603),
    2: (5.56, 5.5, 1.78, 5.18, 1.764729),
    3: (10.51, 0.54, 4.48, 2.48, 1.75983),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.75426, -0.00024665, -5.5503e-06, -2.8815e-06, -1.2889e-07),
    11: (-1.4204, 2.1544e-05, 4.4267e-06, -6.0715e-07, 2.4579e-08),
    17: (-3.8862, 0.0001416, 3.9443e-06, -9.5635e-07, 4.8923e-08),
}  # fmt: skip


def rows(d5, d10, d16, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (40.696, 1.0, 1.84666),  # 1
        (13.476, 5.2, 1.51633),
        (-56.453, 0.17, None),
        (13.46, 2.64, 1.83481),
        (70.639, d5, None),  # 5
        (67.959, 0.5, 1.883),
        (3.914, 2.0, None),
        (-6.347, 0.5, 1.58313),
        (5.624, 1.78, 1.84666),
        (357.817, d10, None),  # 10
        (9.009, 1.71, 1.8061),
        (-197.481, 0.9, None),
        (INF, 1.9, None),
        (17.019, 0.5, 1.84666),
        (5.639, 1.88, 1.48749),  # 15
        (93.344, d16, None),
        (10.496, 2.38, 1.6691),
        (-7.875, 0.5, 1.84666),
        (-17.19, d19, None),
        (INF, 3.6, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6606202B2/example-6")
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
