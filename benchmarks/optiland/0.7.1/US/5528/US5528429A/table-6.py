"""Zoom lens, 7 elements, 39.1 to 116.4 mm, f/3.62 to 10.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d15
    1: (1.5, 11.848, 5.883359),
    2: (5.626, 7.722, 16.959039),
    3: (11.274, 2.074, 59.589528),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (0.0, 0.0, -5.5979e-06, 0.0, 5.9183e-08, 0.0, -1.2537e-09, 0.0, -2.0077e-12, 0.0, 9.222e-14, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 0.0, -9.8155e-05, 0.0, -1.0422e-06, 0.0, 1.0279e-09, 0.0, 6.5717e-11, 0.0, -1.558e-12, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -8.8888e-05, 0.0, -1.7112e-06, 0.0, 2.3555e-08, 0.0, -2.1244e-10, 0.0, -1.626e-12, 0.0, 6.5829e-16, 1.0109e-16, 5.8947e-17),
    10: (0.0, 9.0026e-05, 5.6438e-06, 2.3499e-07, 1.7749e-09, -1.1063e-09, -1.8141e-10, 0.0, -2.0996e-12, 0.0, -1.6717e-14, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 5.3323e-05, 3.4115e-07, -2.0566e-08, -4.5581e-09, -4.2636e-10, -2.3354e-09, -3.863e-11, 7.1526e-12, 0.0, 2.7829e-14, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-16.094, 1.5, 1.8075),  # 1
        (-31.747, 1.0, None),
        (-324.726, 2.0, 1.5168),
        (-17.54, d4, None),
        (18.4, 2.5, 1.84666),  # 5
        (16.017, 4.302, None),
        (210.839, 4.9, 1.5168),
        (-16.613, 2.2, None),
        (INF, d9, None),
        (-42.608, 2.7, 1.6206),  # 10
        (-17.935, 2.302, None),
        (-16.442, 1.5, 1.7725),
        (-114.675, 3.7, None),
        (-14.598, 1.8, 1.7725),
        (-33.373, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5528429A/table-6")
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
