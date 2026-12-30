"""Projection zoom lens, 11 elements, 1 to 1.66 mm, f/1.7 to 2.11. Optiland 0.7.1.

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
    1: (1.314, 1.508, 0.223, 0.026, 0.001545069),
    2: (0.718, 0.924, 0.873, 0.551, 0.001414574),
    3: (0.524, 0.458, 1.207, 0.875, 0.001346973),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (-10.9973, 0.29467, -0.03907, -0.35461, 0.35538, -0.1114, 0.029809, -0.059436, 0.032601, 0.01292, -0.016142, 0.004102),
    2: (0.0, 0.37994, -0.48095, 0.71945, -0.84803, 0.26702, 0.43195, -0.35526, 0.046397, -0.09913, 0.15784, -0.056164),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-4.096, 0.212, 1.491),  # 1
        (INF, 0.627, None),
        (-3.58, 0.087, 1.6385),
        (1.861, d4, None),
        (52.157, 0.197, 1.834),  # 5
        (-3.864, 0.017, None),
        (1.956, 0.188, 1.834),
        (3.666, d8, None),
        (2.382, 0.19, 1.4875),
        (-8.798, d10, None),  # 10
        (-2.609, 0.057, 1.8467),
        (2.419, 0.074, None),
        (-20.334, 0.158, 1.7725),
        (-1.718, 0.079, None),
        (-0.961, 0.069, 1.8052),  # 15
        (3.265, 0.378, 1.6031),
        (-1.433, 0.033, None),
        (16.016, 0.312, 1.8052),
        (-2.01, d19, None),
        (3.146, 0.257, 1.6031),  # 20
        (-7.852, 0.701, None),
        (INF, 1.504, 1.5163),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8270092B2/example-4")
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
