"""Zoom lens, 9 elements, 6.9 to 39 mm, f/1.45 to 1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.35  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d21
    1: (0.8, 6.661, 1.3, 4.08, 0.010681),
    2: (8.597, 2.312, 4.751, 4.978, 0.014423),
    3: (14.097, 1.0, 10.042, 1.0, 0.010135),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00052422, -8.0748e-06, 8.3811e-08),
    16: (0.0, -0.00021782, 5.3798e-06, -1.2592e-07),
}  # fmt: skip


def rows(d5, d10, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (44.4464, 1.0, 1.80518),  # 1
        (23.0374, 4.9, 1.60311),
        (-118.8422, 0.15, None),
        (16.5717, 3.4, 1.60311),
        (37.959, d5, None),  # 5
        (17.5286, 0.9, 1.60311),
        (5.3293, 2.7023, None),
        (-7.3853, 0.9, 1.60311),
        (8.3845, 2.0, 1.80518),
        (44.1064, d10, None),  # 10
        (INF, 1.5, None),
        (8.5536, 3.9, 1.713),
        (-11.1564, 0.2, None),
        (379.5741, 0.8, 1.84666),
        (8.4127, d15, None),  # 15
        (10.5708, 3.2, 1.713),
        (-26.2601, d17, None),
        (INF, 5.1, 1.54771),
        (INF, 1.21, None),
        (INF, 0.6, 1.48749),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5285317A/example-3")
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
