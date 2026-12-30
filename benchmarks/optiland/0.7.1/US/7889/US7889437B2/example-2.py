"""Zoom lens, 13 elements, 1 to 13.73 mm, f/2.87 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d14, d21, d24, d26
    1: (0.17, 3.95, 1.48, 1.05, 1.45, 0.354312),
    2: (5.65, 0.47, 0.28, 2.1, 2.91, 0.350475),
    3: (6.6, 0.26, 0.19, 4.57, 1.4, 0.354773),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.0627526, -0.0131808, 0.00182424, -0.00873109, 0.0069011),
}  # fmt: skip


def rows(d5, d13, d14, d21, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (13.647, 0.33, 1.8061),  # 1
        (5.864, 1.02, 1.496999),
        (170.503, 0.03, None),
        (6.267, 0.76, 1.696797),
        (32.141, d5, None),  # 5
        (9.863, 0.18, 1.882997),
        (1.793, 0.46, None),
        (6.243, 0.15, 1.882997),
        (1.862, 0.58, None),
        (-4.514, 0.14, 1.8061),  # 10
        (50.598, 0.02, None),
        (3.975, 0.29, 1.92286),
        (-13.67, d13, None),
        (INF, d14, None),
        (1.868, 0.62, 1.583126),  # 15
        (32.615, 0.41, None),
        (5.511, 0.21, 1.582673),
        (2.135, 0.04, None),
        (3.024, 0.14, 2.0033),
        (1.265, 0.39, 1.696797),  # 20
        (-9.816, d21, None),
        (4.511, 0.41, 1.754998),
        (-4.113, 0.1, 1.834),
        (27.588, d24, None),
        (INF, 0.14, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7889437B2/example-2")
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
