"""Zoom lens, 5 elements, 25 to 60 mm, f/4.65 to 8.07. Optiland 0.7.1.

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

POSITIONS = {  # d2, d6, d9, d11
    1: (13.9674, 0.6, 22.1613, 6.996918),
    2: (8.9521, 1.623, 18.1107, 21.819197),
    3: (3.6942, 2.8808, 17.6041, 39.227152),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.00014831, -7.9763e-08, 1.8412e-09, 2.3448e-10),
    8: (0.0, -6.1758e-06, 7.8212e-07, -8.104e-09, 2.6741e-10),
    10: (0.0, -3.6116e-06, -7.0161e-07, 1.169e-08, -6.7351e-11),
}  # fmt: skip


def rows(d2, d6, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (51.1567, 1.32, 1.72916),  # 1
        (12.3099, d2, None),
        (12.4512, 4.3, 1.60342),
        (-44.7844, 2.539, None),
        (-25.6832, 1.25, 1.80518),  # 5
        (17.9963, d6, None),
        (20.8125, 3.5, 1.53172),
        (-11.9738, 0.8, None),
        (INF, d9, None),
        (-12.7788, 1.8, 1.72916),  # 10
        (-23.4571, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793532A/example-6")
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
