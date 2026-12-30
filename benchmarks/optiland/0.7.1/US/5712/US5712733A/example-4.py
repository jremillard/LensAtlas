"""Zoom lens, 10 elements, 1 to 16.04 mm, f/1.65 to 2.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d16, d22
    1: (0.23, 5.5, 2.88, 1.430377),
    2: (4.29, 1.44, 1.12, 3.197213),
    3: (5.44, 0.3, 2.0, 2.30937),
}

ASPHERES = {  # surface: K, A4, A6
    13: (1.586, -0.00712, -0.000589),
    20: (19.2, 0.008813, -0.0005197),
}  # fmt: skip


def rows(d5, d11, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (12.478, 0.31, 1.84666),  # 1
        (6.369, 1.26, 1.603112),
        (-42.192, 0.05, None),
        (5.185, 0.69, 1.712995),
        (11.507, d5, None),  # 5
        (9.062, 0.14, 1.804),
        (1.286, 0.57, None),
        (-2.64, 0.14, 1.696797),
        (2.64, 0.18, None),
        (2.873, 0.36, 1.84666),  # 10
        (78.984, d11, None),
        (INF, 0.26, None),
        (4.324, 1.1, 1.583126),
        (-3.501, 0.04, None),
        (-3.84, 0.19, 1.834),  # 15
        (-7.448, d16, None),
        (2.961, 0.17, 1.84666),
        (1.708, 0.03, None),
        (1.792, 1.05, 1.583126),
        (-6.836, 0.71, None),  # 20
        (INF, 1.03, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5712733A/example-4")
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
