"""Zoom lens, 7 elements, 5 to 20 mm, f/2.6 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d13, d17
    1: (16.46, 4.43, 2.42, 0.5876),
    2: (6.98, 10.28, 2.08, 0.589728),
    3: (1.93, 21.75, 1.4, 0.59484),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, -0.0012427, 4.7297e-05, -5.9826e-07, 0.0),
    4: (-1.0, -0.0013841, 5.1363e-05, -8.0877e-07, 1.2108e-09),
    7: (-1.0, 3.3563e-05, 1.044e-05, -1.8565e-06, 0.0),
    8: (-1.0, 9.5556e-05, 8.9799e-06, -2.1914e-06, 0.0),
    12: (-1.0, -0.00011761, 5.3847e-05, -1.9107e-06, 3.9014e-08),
    13: (-1.0, 0.00026787, 2.0924e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (47.746, 0.7, 1.83481),  # 1
        (7.228, 3.25, None),
        (122.138, 0.8, 1.52538),
        (17.567, 0.1, None),
        (20.355, 1.4, 1.92286),  # 5
        (153.831, d6, None),
        (7.612, 2.1, 1.48749),
        (-14.548, 0.1, None),
        (5.034, 1.8, 1.757),
        (-9.244, 0.9, 1.8061),  # 10
        (3.347, d11, None),
        (23.098, 2.0, 1.54358),
        (-15.713, d13, None),
        (INF, 0.5, 1.51633),
        (INF, 0.51, None),  # 15
        (INF, 0.5, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7830614B2/embodiment-2")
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
