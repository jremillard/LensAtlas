"""Zoom lens, 18 elements, 72.1 to 194.96 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4358  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d20, d27, d29, d33
    1: (4.54, 10.8, 7.41, 10.35, 19.4, 12.92927),
    2: (41.92, 6.26, 4.76, 6.22, 19.47, 24.169562),
    3: (71.68, 2.08, 1.92, 0.89, 20.24, 35.773322),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    28: (0.0, 5.18853e-06, -7.31532e-09, 9.88642e-12, -9.60351e-15),
    29: (0.0, 4.82149e-06, 4.51882e-10, 1.78331e-11, -2.21788e-14),
    32: (-1.12051, 1.07692e-05, 1.38612e-08, 4.46577e-12, -5.05179e-15),
    33: (0.0, 1.09708e-05, -3.53804e-11, 1.27312e-11, -2.70651e-14),
}  # fmt: skip


def rows(d5, d10, d20, d27, d29, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (113.172, 7.56, 1.59522),  # 1
        (1056.983, 0.2, None),
        (102.105, 2.7, 1.6134),
        (51.784, 10.83, 1.43875),
        (253.046, d5, None),  # 5
        (237.089, 1.4, 1.59282),
        (39.178, 6.19, None),
        (-85.365, 1.4, 1.70416),
        (53.194, 4.16, 1.85478),
        (1078.556, d10, None),  # 10
        (INF, 1.0, None),
        (53.866, 4.27, 2.00077),
        (538.275, 1.08, None),
        (71.958, 1.4, 1.85685),
        (22.692, 10.52, 1.49691),  # 15
        (-82.495, 2.01, None),
        (-37.108, 1.4, 1.77057),
        (140.883, 0.15, None),
        (39.57, 5.2, 1.81896),
        (407.027, d20, None),  # 20
        (351.705, 1.4, 2.05109),
        (30.854, 9.91, 1.52384),
        (-52.724, 0.09, None),
        (123.194, 3.52, 1.72969),
        (-119.076, 0.2, None),  # 25
        (52.826, 4.71, 1.72956),
        (-282.122, d27, None),
        (223.534, 1.1, 1.55332),
        (22.184, d29, None),
        (-63.362, 3.36, 1.85478),  # 30
        (-35.968, 10.73, None),
        (-20.032, 2.0, 1.55332),
        (-42.741, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10877241B2/data-3")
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
