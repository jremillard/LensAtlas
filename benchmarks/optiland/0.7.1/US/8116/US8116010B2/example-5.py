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

POSITIONS = {  # d4, d9, d17
    1: (1.047, 0.145, -0.001103123),
    2: (0.923, 0.249, -0.001786471),
    3: (0.848, 0.319, -0.002794324),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-13.347, -0.137712, 1.28161, -1.27349, 0.30535, 0.0142085, 0.537595, -0.255331, 0.2847, -1.33861, 0.682328, 2.79358, -6.88018, 6.83997, -2.48574),
    2: (-0.33353, -0.0849687, 1.31848, 0.282931, -3.5351, 2.60009, 1.7275, -0.349918, -1.48867, 1.65313, -7.91038, 5.23875, -5.09785, 20.9584, -15.1156),
}  # fmt: skip


def rows(d4, d9, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-1.46, 0.204, 1.491),  # 1
        (-2.029, 0.246, None),
        (-5.485, 0.065, 1.4875),
        (0.995, d4, None),
        (2.11, 0.199, 1.7725),  # 5
        (-8.757, 0.574, None),
        (INF, 1.18, None),
        (6.695, 0.128, 1.713),
        (-2.237, d9, None),
        (-1.301, 0.094, 1.8052),  # 10
        (3.167, 0.049, None),
        (-19.568, 0.366, 1.713),
        (-1.486, 0.167, None),
        (1.728, 0.277, 1.713),
        (-8.69, 0.599, None),  # 15
        (INF, 1.269, 1.5163),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8116010B2/example-5")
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
