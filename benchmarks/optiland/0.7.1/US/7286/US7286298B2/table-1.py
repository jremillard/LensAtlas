"""Zoom lens, 11 elements, 8.12 to 53.51 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.41  # no value depends on it

POSITIONS = {  # d3, d10, d17, d19, d23
    1: (0.5, 24.361, 5.351, 4.992, 1.0393),
    2: (14.258, 10.603, 8.812, 6.766, 1.03372),
    3: (22.661, 2.2, 23.67, 3.673, 1.0108),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.5838e-05, 1.2695e-06, -2.9413e-08, 6.0506e-10),
    16: (0.0, -0.00026, -7.2e-06, -3.8e-07, 1.2e-08),
    17: (0.0, 4.6e-05, -1.9159e-06, -9.3718e-09, -9.6597e-09),
    18: (0.0, -0.0001147, -1.3649e-06, 2.291e-08, -1.6758e-09),
    19: (0.0, -0.00011417, -6.2587e-07, -2.0822e-08, -8.8249e-10),
}  # fmt: skip


def rows(d3, d10, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (28.247, 1.2, 1.84666),  # 1
        (18.76, 4.98, 1.66672),
        (260.29, d3, None),
        (59.8, 1.0, 1.72916),
        (7.788, 4.03, None),  # 5
        (-52.375, 0.05, 1.50706),
        (-69.979, 0.8, 1.72916),
        (28.667, 0.2, None),
        (15.2, 1.86, 1.84666),
        (52.331, d10, None),  # 10
        (12.757, 1.59, 1.72916),
        (488.822, 0.49, None),
        (7.558, 2.4, 1.62299),
        (-62.278, 0.89, 1.69895),
        (6.086, 1.74, None),  # 15
        (13.0, 1.0, 1.525),
        (14.44, d17, None),
        (12.847, 2.12, 1.525),
        (112.339, d19, None),
        (INF, 1.35, 1.5488),  # 20
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7286298B2/table-1")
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
