"""Zoom lens, 11 elements, 4.167 to 56.25 mm, f/1.45 to 1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d10, d14, d17, d19
    1: (0.6, 25.935, 8.3053, 2.0108, 1.774322),
    2: (19.415, 7.12, 4.6678, 5.6483, 1.777528),
    3: (23.42, 3.115, 6.6035, 3.7126, 1.776258),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -2.27425e-06, 2.61039e-07, -1.12618e-07, 8.34883e-10),
    11: (0.0, -0.000131558, -8.26093e-07, 3.09874e-08, -1.31465e-11),
    12: (0.0, 0.000257561, -1.25429e-06, 9.21017e-08, -1.15056e-09),
    15: (0.0, -0.00019324, -1.33396e-06, 9.29033e-08, -3.91206e-09),
}  # fmt: skip


def rows(d5, d10, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (57.356, 1.5, 1.84666),  # 1
        (29.666, 9.0, 1.60311),
        (-325.613, 0.25, None),
        (27.006, 5.25, 1.6779),
        (84.223, d5, None),  # 5
        (84.223, 1.0, 1.7725),
        (7.324, 4.25, None),
        (-11.842, 1.0, 1.66547),
        (8.418, 3.5, 1.80518),
        (358.315, d10, None),  # 10
        (9.38, 4.63, 1.60602),
        (-12.936, 0.88, None),
        (-27.143, 0.88, 1.80518),
        (23.067, d14, None),
        (17.011, 4.0, 1.60602),  # 15
        (-7.236, 0.88, 1.80518),
        (-12.235, d17, None),
        (INF, 4.0, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5940221A/example-6")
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
