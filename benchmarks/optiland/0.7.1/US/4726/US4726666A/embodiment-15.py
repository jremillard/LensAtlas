"""Zoom lens for a 35 mm camera, 7 elements, 42.02 to 72 mm, f/3.6 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d4, d14
    1: (28.3, 39.54),
    2: (12.7, 46.62),
    3: (1.0, 55.72),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    11: (5.45002, -1.58378e-06, -2.75146e-08, -1.87825e-07, -2.1065e-08, 1.51872e-12, 3.16137e-10, 4.99426e-11, 2.48801e-12, -7.8854e-13),
    12: (-34.6966, 1.36769e-05, -1.55368e-06, -4.89078e-08, 1.0005e-08, 1.04251e-09, -3.20831e-11, -1.62683e-11, -4.06183e-13, 6.63433e-13),
}  # fmt: skip


def rows(d4, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-2288.753, 1.6, 1.717),  # 1
        (26.014, 4.77, None),
        (30.391, 3.5, 1.71736),
        (63.33, d4, None),
        (27.284, 3.0, 1.60311),  # 5
        (-435.268, 0.2, None),
        (20.258, 3.0, 1.58913),
        (79.682, 3.0, None),
        (310.062, 5.99, 1.80518),
        (16.079, 4.06, None),  # 10
        (-68.43, 1.2, 1.67003),
        (-96.486, 0.5, None),
        (37.726, 2.5, 1.68893),
        (-673.486, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726666A/embodiment-15")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
