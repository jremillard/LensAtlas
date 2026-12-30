"""Zoom lens, 8 elements, 38.9 to 131 mm, f/4.86 to 11.59. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d16
    1: (2.0, 9.99976, 7.123844),
    2: (6.82366, 5.08982, 23.170616),
    3: (11.10539, 0.95, 56.122689),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.6134e-07, -6.5641e-08, 2.433e-09, -1.2582e-11),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    10: (0.0, 8.1012e-05, -9.2536e-07, 2.4306e-08, -1.1943e-09),
    11: (0.0, 6.2104e-05, -2.445e-06, 7.1762e-08, -7.7274e-10),
    15: (0.0, 7.9945e-05, 9.1737e-07, -6.5183e-09, 4.7491e-11),
}  # fmt: skip


def rows(d4, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (11.3217, 2.5, 1.51633),  # 1
        (-43.4496, 0.1, None),
        (-45.6229, 1.0, 1.8044),
        (54.9597, d4, None),
        (-19.1025, 1.0564, 1.72916),  # 5
        (-40.414, 0.8218, None),
        (INF, 0.6, None),
        (23.0124, 1.708, 1.788),
        (11.3881, 3.4132, 1.51633),
        (-14.6457, d10, None),  # 10
        (-9.1999, 0.75, 1.788),
        (-42.2203, 0.11, None),
        (-47.3194, 3.88, 1.72151),
        (-15.7864, 0.45, None),
        (-12.3668, 1.5, 1.497),  # 15
        (-81.3068, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6327100B1/example-1")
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
