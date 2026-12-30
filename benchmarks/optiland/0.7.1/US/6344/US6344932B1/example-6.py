"""Zoom lens, 11 elements, 1 to 11.74 mm, f/1.65 to 2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d16, d19, d21
    1: (0.12, 3.12, 1.61, 1.19, 0.1706349),
    2: (2.45, 0.79, 0.67, 2.13, 0.1705564),
    3: (2.89, 0.35, 1.81, 0.99, 0.1999681),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-3.80405, -0.106002, -0.426638, 2.57527, -7.02514, 6.79594),
    12: (-2.43407, -0.00505963, 0.00213343, -0.00134666, 4.49802e-05, 0.0),
    19: (-94.0689, -0.0509988, 0.0624664, -0.0339619, -0.0388921, 0.0424493),
}  # fmt: skip


def rows(d5, d10, d16, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (7.747, 0.24, 1.84666),  # 1
        (3.961, 1.27, 1.696797),
        (-41.754, 0.04, None),
        (3.151, 0.62, 1.603112),
        (6.914, d5, None),  # 5
        (5.095, 0.12, 1.882997),
        (1.037, 0.54, None),
        (-1.566, 0.28, 1.66532),
        (1.339, 0.41, 1.84666),
        (22.243, d10, None),  # 10
        (INF, 0.19, None),
        (2.178, 0.88, 1.58313),
        (-2.476, 0.12, 1.84666),
        (-3.174, 0.04, None),
        (2.304, 0.14, 1.84666),  # 15
        (1.773, d16, None),
        (2.676, 0.12, 1.84666),
        (1.527, 0.64, 1.58313),
        (-6.039, d19, None),
        (INF, 0.71, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6344932B1/example-6")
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
