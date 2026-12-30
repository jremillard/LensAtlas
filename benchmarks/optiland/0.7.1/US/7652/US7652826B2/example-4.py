"""Zoom lens, 5 elements, 5.8 to 22.2 mm, f/2.95 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (17.07, 1.56, 6.64),
    2: (5.95, 1.56, 11.02),
    3: (0.49, 1.57, 19.21),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000398131, 5.35977e-06, -5.75098e-07, 6.89098e-09),
    6: (-0.272, -5.88555e-07, 5.16624e-06, 6.09708e-07, 0.0),
    8: (0.0, 0.000438763, -3.60378e-05, -1.51518e-06, 0.0),
    10: (2.233, 0.000388532, -7.90831e-06, -2.2224e-05, 2.80129e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-44.119, 0.7, 1.883),  # 1
        (6.743, 2.11, None),
        (13.925, 1.48, 2.00069),
        (67.476, d4, None),
        (INF, 0.0, None),  # 5
        (3.809, 3.42, 1.497),
        (-13.13, 1.14, 2.00069),
        (-19.141, 0.1, None),
        (INF, d9, None),
        (-4.878, 0.7, 1.90366),  # 10
        (-8.942, d11, None),
        (INF, 0.5, 1.53996),
        (INF, 0.5, None),
        (INF, 0.49, 1.51633),
        (INF, 0.58, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7652826B2/example-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
