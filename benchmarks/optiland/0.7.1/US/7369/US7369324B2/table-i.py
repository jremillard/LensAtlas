"""Zoom lens, 10 elements, 18.5 to 52.999 mm, f/3.57 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.93  # no value depends on it

POSITIONS = {  # d6, d11, d14, d20
    1: (36.02626, 5.20191, 12.32047, 38.79983),
    2: (13.70069, 10.02807, 6.13537, 52.374822),
    3: (2.0, 12.49651, 2.0, 76.039039),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    2: (-0.4639, -2.0093e-05, -7.78e-07, 3.1674e-06, -3.5011e-07, 0.0, 1.5631e-09, 0.0, -4.9635e-12, 0.0, 7.5634e-15),
}  # fmt: skip


def rows(d6, d11, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (44.3542, 2.0, 1.804398),  # 1
        (14.8923, 9.1138, None),
        (313.3575, 2.0, 1.733997),
        (28.9589, 1.1736, None),
        (25.9778, 4.3567, 1.84666),  # 5
        (82.7875, d6, None),
        (230.3233, 1.634, 1.531717),
        (-49.3813, 0.2, None),
        (25.9331, 2.8425, 1.567322),
        (-33.6709, 1.1, 1.84666),  # 10
        (3054.3493, d11, None),
        (INF, 1.5, None),
        (-266.6137, 1.1, 1.48749),
        (37.0117, d14, None),
        (-129.3274, 2.625, 1.51633),  # 15
        (-28.3864, 0.2, None),
        (266.8718, 3.4563, 1.563839),
        (-28.163, 0.9598, None),
        (-21.5867, 1.2, 1.84666),
        (-34.2053, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7369324B2/table-i")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
