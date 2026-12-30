"""Zoom lens, 9 elements, 38.9 to 196.13 mm, f/5.6 to 12.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (2.83, 17.57, 8.860794),
    2: (17.0, 8.38, 45.829074),
    3: (27.92, 4.24, 81.008856),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -1.207e-05, -3.4901e-07, 0.0),
    13: (0.0, -2.5346e-05, -1.3073e-06, 1.8125e-08),
    14: (0.0, -0.00015353, -1.3955e-06, 9.634e-09),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-31.546, 1.5, 1.84666),  # 1
        (-43.635, 0.1, None),
        (31.99, 3.18, 1.48749),
        (-95.898, d4, None),
        (-15.467, 1.16, 1.804),  # 5
        (11.478, 2.97, 1.84666),
        (-103.478, 0.06, None),
        (56.759, 0.8, 1.84666),
        (11.07, 3.77, 1.58913),
        (-19.7, 1.0, None),  # 10
        (85.211, 4.5, 1.58913),
        (-21.548, d12, None),
        (-143.713, 3.6, 1.58547),
        (-26.872, 2.07, None),
        (-10.674, 1.5, 1.72916),  # 15
        (127.604, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6958866B2/embodiment-2")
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
