"""Zoom lens, 9 elements, 4.371 to 12.622 mm, f/2.32 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d8, d16, d18
    1: (18.99, 0.5, 4.377641),
    2: (15.85, 1.25, 4.319412),
    3: (1.0, 11.73, 2.467048),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.000637232, -4.39285e-06, -1.16573e-06, 3.24269e-08),
    12: (0.0, 0.000349239, -1.39146e-05, 3.75806e-06, 5.39048e-09),
    17: (0.0, -0.00122514, -1.0483e-05, -6.78577e-07, 4.26779e-08),
}  # fmt: skip


def rows(d8, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (26.445, 1.1, 1.6968),  # 1
        (11.792, 2.81, None),
        (68.2, 1.0, 1.6968),
        (14.028, 3.16, None),
        (-23.225, 0.9, 1.883),  # 5
        (-4325.882, 1.34, None),
        (-20.775, 1.72, 1.80518),
        (-11.656, d8, None),
        (INF, 1.7, None),
        (6.001, 2.03, 1.60311),  # 10
        (-18.104, 2.19, None),
        (132.728, 1.01, 1.61272),
        (-11.24, 0.5, 1.74077),
        (4.411, 1.28, None),
        (7.374, 1.11, 1.60342),  # 15
        (53.534, d16, None),
        (88.907, 4.56, 1.56384),
        (-8.781, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6614599B1/example-6")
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
