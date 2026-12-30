"""Zoom lens, 15 elements, 17.55 to 53.4 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.88  # no value depends on it

POSITIONS = {  # d8, d15, d21, d28
    1: (43.7307, 1.35, 18.8645, 40.55405),
    2: (16.1123, 12.5076, 14.5389, 43.93971),
    3: (1.75, 25.5455, 5.6812, 55.34013),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-1.0, -2.809e-06, -7.0587e-09, 1.8521e-11, -7.692e-14, 5.467e-17),
    9: (0.0, -3.2137e-06, 3.9454e-09, -7.5275e-13, 0.0, 0.0),
    14: (0.0, 1.2002e-06, -2.7278e-09, 2.2332e-12, -3.4465e-15, 0.0),
}  # fmt: skip


def rows(d8, d15, d21, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (43.0102, 2.0, 1.62041),  # 1
        (21.3899, 11.2854, None),
        (59.7338, 2.0, 1.744429),
        (32.3245, 8.1026, None),
        (-65.6686, 1.3, 1.56907),  # 5
        (96.9021, 0.2, None),
        (69.0297, 3.3904, 1.80518),
        (426.3566, d8, None),
        (92.4945, 3.4356, 1.6779),
        (-186.162, 0.1, None),  # 10
        (-1876.6557, 1.0, 1.80518),
        (38.6412, 6.0, 1.64),
        (-79.2843, 4.746, None),
        (49.2354, 5.9545, 1.637055),
        (-123.3871, d15, None),  # 15
        (INF, 1.2, None),
        (121.9585, 3.6731, 1.84666),
        (-31.0894, 1.0, 1.804),
        (35.1118, 3.2174, None),
        (-26.8809, 1.0, 1.804),  # 20
        (-65.7049, d21, None),
        (-197.0467, 4.6157, 1.618),
        (-32.6618, 0.1, None),
        (173.9124, 2.3568, 1.49782),
        (-118.9824, 0.1, None),  # 25
        (89.9876, 5.0362, 1.49782),
        (-27.9105, 1.0, 1.84666),
        (-77.7117, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7126759B2/example-2")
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
