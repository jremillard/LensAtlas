"""Zoom lens for a 35 mm camera, 8 elements, 36.22 to 68.3 mm, f/3.6 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d16
    1: (30.0, 38.86),
    2: (13.2, 46.81),
    3: (0.8, 57.86),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    13: (-7.54546, 1.77893e-07, -2.09121e-07, 5.36071e-08, 2.19981e-08, 4.45507e-09, 6.63674e-10, 7.76937e-11, 6.54205e-12, 1.21333e-13),
    14: (-14.333, 4.53363e-06, 1.8303e-06, 2.67232e-07, 2.97545e-08, 2.85368e-09, 2.82284e-10, 3.89524e-11, 7.66816e-12, 1.64786e-12),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (105.572, 1.4, 1.72),  # 1
        (25.981, 2.4, None),
        (45.021, 1.4, 1.7725),
        (30.015, 5.0, None),
        (28.568, 3.2, 1.7847),  # 5
        (48.386, d6, None),
        (19.592, 4.0, 1.60311),
        (213.689, 2.6, None),
        (19.245, 3.6, 1.60311),
        (53.724, 0.7, None),  # 10
        (492.523, 4.5, 1.80518),
        (16.307, 2.8, None),
        (-26.218, 1.5, 1.7725),
        (-29.215, 0.2, None),
        (26.166, 2.0, 1.6727),  # 15
        (90.185, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726666A/embodiment-13")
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
