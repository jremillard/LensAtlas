"""Camera lens, 8 elements, 5.98 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # object distance, d7, d13, d15
    1: (INF, 3.96, 3.42, 5.52),
    2: (300.0, 3.8, 3.58, 5.52),
    3: (125.0, 3.6, 3.71, 5.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.82391, 3.31963e-05, -2.95366e-06, -1.27633e-07, -1.85327e-09),
    6: (0.0, 2.42187e-05, -1.63597e-06, 1.14965e-07, -2.86332e-09),
    14: (-26.92849, 0.000483215, -2.95824e-05, 7.23757e-07, -1.04774e-08),
}  # fmt: skip


def rows(d7, d13, d15):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (30.355, 1.2, 1.43875),  # 1
        (6.7, 2.29, None),
        (13.832, 1.2, 1.51633),
        (5.0, 9.48, None),
        (18.805, 1.79, 1.6935),  # 5
        (-27.648, 4.99, None),
        (INF, d7, None),
        (26.537, 2.19, 1.43875),
        (-9.0, 1.0, 1.71736),
        (-20.855, 0.2, None),  # 10
        (23.697, 1.0, 1.71736),
        (10.43, 2.39, 1.603),
        (-28.971, d13, None),
        (15.605, 1.21, 1.51633),
        (33.725, d15, None),  # 15
        (INF, 1.24, 1.5),
        (INF, 0.898758, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7869143B2/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
print(json.dumps(out))
