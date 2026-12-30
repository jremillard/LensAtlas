"""Projection lens, 6 elements, 97.38 to 197.32 mm, f/2.8 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (110.86, 64.47),
    2: (23.27, 152.01),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (44.26008, 3.75484e-06, 1.20343e-06, -2.24293e-08, -3.63794e-11, 8.36121e-12, -1.61544e-13, 1.38167e-15, -4.57422e-18),
    2: (-1.19411, -7.14084e-06, 2.89317e-06, -7.72677e-08, 9.54519e-10, 9.51291e-12, -4.77554e-13, 5.71432e-15, -2.43865e-17),
    9: (-12.96262, 0.0, 3.13464e-06, 0.0, -4.68546e-09, 0.0, 1.44703e-12, 0.0, -2.95463e-16),
    10: (-4.68709, 0.0, 1.90194e-06, 0.0, -1.83504e-09, 0.0, -4.66091e-13, 0.0, 4.44571e-16),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-11399.69, 20.24, 1.80417),  # 1
        (85.99, 33.99, None),
        (104.97, 35.78, 1.92207),
        (146.05, d4, None),
        (INF, -8.1, None),  # 5
        (78.7, 70.03, 1.75455),
        (-78.7, 11.74, 1.80441),
        (287.4, 7.61, None),
        (72.93, 12.14, 1.51035),
        (71.99, d10, None),  # 10
        (310.31, 32.38, 1.84555),
        (-1556.78, 20.0, None),
        (INF, 10.12, 1.5168),
        (INF, 13.95, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7292395B2/embodiment-1")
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
print(json.dumps(out))
