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
    1: (20.465, 1.65, 5.7, 3.75, 3.828795),
    2: (12.054, 10.062, 2.446, 7.004, 3.82878),
    3: (1.0, 21.115, 4.604, 4.846, 3.829381),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -0.00027774, -6.2099e-06, 1.181e-07, -5.0638e-09, -9.6666e-11),
    11: (0.0, 5.9774e-05, -3.0326e-07, -4.8249e-09, 1.5627e-10, 9.9175e-13),
    14: (0.0, 0.00012746, 2.0864e-06, -9.0941e-08, 1.0499e-08, -3.1453e-10),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (20.586, 1.3, 1.8335),  # 1
        (14.901, 1.0, None),
        (16.139, 4.3, 1.6968),
        (426.257, d4, None),
        (-68.241, 1.0, 1.7545),  # 5
        (5.999, 2.25, None),
        (29.372, 1.925, 1.84666),
        (1689.846, d8, None),
        (INF, d9, None),
        (12.696, 3.2, 1.7725),  # 10
        (147.788, 4.2, None),
        (35.397, 1.3, 1.8335),
        (8.866, 3.2, 1.7725),
        (-67.908, d14, None),
        (INF, 5.5, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-41")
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
