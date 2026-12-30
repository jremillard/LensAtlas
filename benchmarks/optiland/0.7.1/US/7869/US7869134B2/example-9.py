"""Zoom lens, 6 elements, 3.8 to 10.7 mm, f/2.8 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.19  # no value depends on it

POSITIONS = {  # d6, d10, d12
    1: (5.036, 1.224, 2.218),
    2: (1.659, 5.902, 1.077),
    3: (0.5, 8.84, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.00182, -0.000208, -2.14e-05, -4.88e-07),
    10: (0.0, 0.00991, 0.000455, 0.000267, -2.94e-05),
    12: (0.0, 0.00224, -0.000237, 1.61e-05, -5.2e-07),
}  # fmt: skip


def rows(d6, d10, d12):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (8.783, 0.5, 1.7545),  # 1
        (3.794, 1.598, None),
        (-52.859, 0.5, 1.7545),
        (7.987, 0.1, None),
        (5.381, 1.058, 1.7985),  # 5
        (14.015, d6, None),
        (INF, 0.1, None),
        (3.948, 2.034, 1.85),
        (-2.663, 2.0, 1.72176),
        (5.014, d10, None),  # 10
        (440.397, 1.271, 1.80518),
        (-8.752, d12, None),
        (INF, 0.5, 1.5168),
        (INF, 0.5, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7869134B2/example-9")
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
