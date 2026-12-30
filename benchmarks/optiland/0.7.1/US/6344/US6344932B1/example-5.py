"""Zoom lens, 12 elements, 1 to 11.74 mm, f/1.65 to 2.91. Optiland 0.7.1.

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
    1: (0.12, 3.11, 1.5, 1.19, 0.3494057),
    2: (2.45, 0.79, 0.65, 2.04, 0.3427883),
    3: (2.89, 0.35, 1.7, 0.99, 0.3420007),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-1.38194, -0.0281718, -0.142572, 0.291703, -0.534313, 0.500674),
    12: (-0.0827105, -0.0356699, -0.000136587, -0.00262035, 4.54823e-05, 0.0),
    17: (-16.7686, 0.0876614, -0.0478988, -0.0291551, 0.067982, -0.0293587),
}  # fmt: skip


def rows(d5, d10, d16, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (7.586, 0.24, 1.84666),  # 1
        (3.892, 1.24, 1.696797),
        (-42.787, 0.04, None),
        (3.272, 0.64, 1.603112),
        (7.569, d5, None),  # 5
        (7.455, 0.12, 1.882997),
        (1.083, 0.53, None),
        (-1.578, 0.28, 1.66532),
        (1.393, 0.4, 1.84666),
        (38.755, d10, None),  # 10
        (INF, 0.19, None),
        (1.705, 0.92, 1.58313),
        (-4.019, 0.12, 1.84666),
        (-4.815, 0.04, None),
        (2.346, 0.13, 1.84666),  # 15
        (1.529, d16, None),
        (2.684, 0.61, 1.58313),
        (-2.037, 0.12, 1.84666),
        (-4.083, d19, None),
        (INF, 0.71, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6344932B1/example-5")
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
