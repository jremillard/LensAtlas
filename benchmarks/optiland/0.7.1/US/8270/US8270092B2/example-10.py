"""Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.62 to 2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19, d23
    1: (1.125, 1.241, 0.158, 0.021, 0.01092377),
    2: (0.498, 1.044, 0.472, 0.525, 0.01111825),
    3: (0.342, 0.902, 0.602, 0.691, 0.01156673),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    1: (-45.091, 0.22536, -0.11346, -0.021071, 0.045134, 0.037777, -0.094121, 0.052811),
    2: (3.6585, 0.36042, -0.35955, 0.21647, -0.069602, -0.018838, -0.01897, 0.036918),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-3.608, 0.197, 1.491),  # 1
        (-9.417, 0.44, None),
        (-2.252, 0.062, 1.5163),
        (1.458, d4, None),
        (-13.519, 0.16, 1.834),  # 5
        (-3.039, 0.009, None),
        (1.587, 0.202, 1.713),
        (4.65, d8, None),
        (1.574, 0.26, 1.6385),
        (-11.321, d10, None),  # 10
        (-2.112, 0.043, 1.8052),
        (1.436, 0.074, None),
        (-4.107, 0.107, 1.6968),
        (-1.254, 0.053, None),
        (-0.773, 0.065, 1.7552),  # 15
        (3.02, 0.265, 1.713),
        (-1.211, 0.155, None),
        (15.354, 0.206, 1.8052),
        (-2.134, d19, None),
        (2.732, 0.289, 1.6031),  # 20
        (-4.465, 0.539, None),
        (INF, 1.025, 1.5163),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8270092B2/example-10")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
