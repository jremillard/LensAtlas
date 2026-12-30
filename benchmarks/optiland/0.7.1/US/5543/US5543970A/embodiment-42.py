"""Zoom lens, 7 elements, 37.9 to 6.7 mm, f/2.12 to 1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16
    1: (20.455, 1.65, 5.7, 3.75, 3.090796),
    2: (12.014, 10.091, 2.33, 7.12, 3.089406),
    3: (1.0, 21.105, 4.369, 5.081, 3.088692),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -0.00023031, -6.0552e-06, 1.9549e-07, -4.5141e-09, -1.0383e-10),
    10: (0.0, -4.5072e-05, -6.0399e-07, 5.2402e-08, -1.601e-09, 1.5809e-11),
    14: (0.0, 0.00014732, 1.634e-06, -1.0337e-07, 1.38e-08, -4.6038e-10),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (20.634, 1.3, 1.8335),  # 1
        (14.839, 1.0, None),
        (16.057, 4.3, 1.6968),
        (453.93, d4, None),
        (-65.462, 1.0, 1.7545),  # 5
        (6.393, 2.25, None),
        (19.739, 1.925, 1.84666),
        (45.139, d8, None),
        (INF, d9, None),
        (12.512, 3.2, 1.7725),  # 10
        (170.856, 4.2, None),
        (33.315, 1.3, 1.8335),
        (8.489, 3.2, 1.7725),
        (-73.627, d14, None),
        (INF, 5.5, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-42")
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
