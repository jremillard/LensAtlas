"""Zoom lens, 14 elements, 1 to 19.5 mm, f/1.65 to 3.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d13, d19, d22, d27
    1: (0.14, 5.97, 0.75, 2.52, 0.292605),
    2: (5.23, 0.81, 2.6, 0.73, 0.292946),
    3: (6.2, 0.26, 0.26, 2.66, 0.292373),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.578318, -0.00811169, -0.000161157, 1.86577e-05, 9.49501e-05, -3.05828e-05),
    25: (-4.81606, -0.0411528, 0.101847, -0.051864, -0.117372, 0.100029),
}  # fmt: skip


def rows(d6, d13, d19, d22, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (9.932, 0.29, 1.84666),  # 1
        (6.622, 0.15, None),
        (7.398, 0.9, 1.43387),
        (-27.686, 0.05, None),
        (5.289, 0.72, 1.603112),  # 5
        (19.119, d6, None),
        (48.055, 0.15, 2.0033),
        (1.43, 0.46, None),
        (-2.922, 0.15, 1.772499),
        (-29.708, 0.05, None),  # 10
        (3.28, 0.76, 1.84666),
        (-2.028, 0.12, 1.834807),
        (16.076, d13, None),
        (INF, 0.32, None),
        (5.17, 0.79, 1.696797),  # 15
        (-5.998, 0.05, None),
        (25.369, 0.17, 1.846659),
        (2.546, 1.1, 1.696797),
        (-4.534, d19, None),
        (-4.579, 0.15, 1.603112),  # 20
        (1.525, 0.49, 1.84666),
        (2.939, d22, None),
        (2.32, 0.15, 1.84666),
        (1.184, 1.23, 1.583126),
        (-2.18, 0.24, None),  # 25
        (INF, 0.9, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7187504B2/example-3")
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
