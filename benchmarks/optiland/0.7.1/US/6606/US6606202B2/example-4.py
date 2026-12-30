"""Zoom lens, 12 elements, 4.31 to 42.12 mm, f/1.65 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d12, d19, d22, d24
    1: (1.03, 20.81, 3.82, 3.02, 1.785848),
    2: (3.9, 17.94, 3.21, 3.63, 1.785018),
    3: (15.37, 6.46, 1.13, 5.71, 1.78608),
    4: (20.15, 1.68, 4.14, 2.7, 1.785705),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.78389, -2.9588e-06, -2.9295e-07, 1.155e-08, -3.5684e-11),
    20: (0.58552, -4.251e-05, 9.2171e-07, 1.1404e-08, -7.2359e-10),
}  # fmt: skip


def rows(d5, d12, d19, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (44.565, 1.45, 1.84666),  # 1
        (25.04, 7.24, 1.48749),
        (-203.743, 0.2, None),
        (21.679, 3.65, 1.7725),
        (59.17, d5, None),  # 5
        (82.998, 0.6, 1.84666),
        (5.153, 2.53, None),
        (-14.931, 0.5, 1.83481),
        (45.695, 0.41, None),
        (12.315, 2.71, 1.84666),  # 10
        (-11.907, 0.5, 1.48749),
        (18.654, d12, None),
        (INF, 3.3, None),
        (11.96, 2.05, 1.8061),
        (145.708, 3.12, None),  # 15
        (18.859, 0.5, 1.84666),
        (6.813, 2.94, 1.48749),
        (-59.298, 1.11, None),
        (INF, d19, None),
        (14.619, 2.4, 1.7433),  # 20
        (-14.858, 0.5, 1.84666),
        (-202.34, d22, None),
        (INF, 3.6, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6606202B2/example-4")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
