"""Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d15, d17
    1: (0.842, 0.156, 0.626, -0.01023812),
    2: (0.733, 0.256, 0.635, -0.01134916),
    3: (0.658, 0.313, 0.652, -0.01126754),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-8.33893, -0.121401, 1.31704, -1.28671, 0.179222, 0.0507884, 0.649625, -0.199321, 0.237982, -1.43432, 0.602922, 2.80198, -6.70309, 6.93096, -2.63447),
    2: (-0.26699, -0.0812686, 1.14489, 0.237898, -3.05651, 2.50393, 1.1934, -0.676701, -1.2345, 2.35031, -7.22918, 5.14312, -6.13899, 19.5252, -13.5714),
}  # fmt: skip


def rows(d4, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-1.657, 0.209, 1.491),  # 1
        (-2.064, 0.283, None),
        (-3.295, 0.065, 1.4875),
        (0.949, d4, None),
        (1.994, 0.194, 1.7725),  # 5
        (-6.484, 0.47, None),
        (INF, 1.098, None),
        (153.134, 0.132, 1.713),
        (-1.695, d9, None),
        (-1.067, 0.057, 1.7618),  # 10
        (2.631, 0.048, None),
        (24.026, 0.366, 1.713),
        (-1.573, 0.042, None),
        (2.065, 0.325, 1.713),
        (-2.924, d15, None),  # 15
        (INF, 1.269, 1.5163),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8116010B2/example-7")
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
