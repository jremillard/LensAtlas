"""Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d10, d18
    1: (1.081, 0.092, -0.0003501908),
    2: (0.945, 0.176, -0.001048528),
    3: (0.862, 0.232, -0.00109773),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (5.179, -0.322821, 2.32736, -3.02198, 1.04087, 0.889654, 1.18609, -1.6882, 0.225705, -4.56955, 4.40029, 14.8691, -39.1562, 39.4074, -15.0538),
    2: (4.27549, -0.298407, 2.04736, -1.16079, -4.7099, 7.31615, 3.06011, -5.53551, -8.57346, 10.6323, -17.8951, 39.3643, -49.4291, 64.5666, -42.2588),
    9: (0.0, 0.0, -0.0272295, 0.0, -0.0971849, 0.0, 0.17745, 0.0, -0.929171, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 0.0, 0.0412943, 0.0, -0.0495121, 0.0, 0.0798072, 0.0, -0.711639, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-2.479, 0.209, 1.491),  # 1
        (-2.528, 0.258, None),
        (-2.495, 0.084, 1.5163),
        (0.919, d4, None),
        (INF, 0.315, None),  # 5
        (3.673, 0.158, 1.7725),
        (-3.574, 0.486, None),
        (INF, 1.054, None),
        (8.941, 0.29, 1.5686),
        (-1.391, d10, None),  # 10
        (-1.568, 0.067, 1.8052),
        (8.606, 0.037, None),
        (-18.733, 0.315, 1.4875),
        (-1.533, 0.237, None),
        (1.96, 0.234, 1.5891),  # 15
        (INF, 0.705, None),
        (INF, 1.363, 1.5163),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8116010B2/example-2")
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
