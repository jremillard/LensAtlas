"""Zoom lens, 7 elements, 42.07 to 72 mm, f/3.6 to 4.6. Optiland 0.7.1.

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
    1: (28.3, 39.443464),
    2: (12.7, 46.561049),
    3: (1.0, 55.694719),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    13: (-17.8548, 1.75002e-05, -1.76227e-06, -3.25276e-07, -2.97348e-08, -1.51552e-09, 4.18409e-11, 1.67705e-11, 1.01047e-13, -8.21361e-13),
    14: (-4.87333, 1.2534e-06, -7.29761e-07, -2.26702e-07, -3.05027e-08, -2.13313e-09, 3.93265e-11, 2.98463e-11, 2.08242e-12, -8.68686e-13),
}  # fmt: skip


def rows(d4, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (1291.128, 1.6, 1.717),  # 1
        (25.142, 4.83, None),
        (29.222, 3.5, 1.71736),
        (58.469, d4, None),
        (26.347, 3.0, 1.60311),  # 5
        (-522.955, 0.2, None),
        (20.203, 3.0, 1.60311),
        (78.54, 3.0, None),
        (246.859, 4.7, 1.80518),
        (16.887, 5.32, None),  # 10
        (-68.534, 1.2, 1.67003),
        (-197.087, 0.5, None),
        (39.076, 2.5, 1.6727),
        (-316.71, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726666A/embodiment-11")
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
