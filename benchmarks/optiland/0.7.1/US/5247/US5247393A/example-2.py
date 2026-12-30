"""Zoom lens, 11 elements, 1 to 7.6 mm, f/2.25 to 3.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d19
    1: (0.09, 1.6, 0.48, 0.6589591),
    2: (1.92, 0.67, 0.34, 1.054149),
    3: (2.41, 0.16, 0.2, 0.6517622),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -0.00178604, -0.00021456, -0.000194715),
    12: (0.0, -0.144964, -0.0612949, -0.0296888),
    17: (0.0, 0.234802, 0.259415, 0.333486),
}  # fmt: skip


def rows(d5, d10, d11, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (17.9276, 0.1389, 1.80518),  # 1
        (3.6887, 0.5278, 1.49171),
        (-4.6165, 0.0278, None),
        (2.2349, 0.4028, 1.49171),
        (8.8996, d5, None),  # 5
        (1.7127, 0.0694, 1.834),
        (1.0418, 0.2911, None),
        (-1.3543, 0.0694, 1.7725),
        (0.6476, 0.2917, 1.84666),
        (2.4861, d10, None),  # 10
        (INF, d11, None),
        (1.1124, 0.4901, 1.49171),
        (-1.4505, 0.0694, 1.84666),
        (-4.5319, 0.3195, 1.49171),
        (-1.5027, 1.386, None),  # 15
        (0.8324, 0.4243, 1.49171),
        (1.2798, 0.2091, None),
        (-0.8914, 0.0694, 1.84666),
        (-1.3397, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5247393A/example-2")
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
