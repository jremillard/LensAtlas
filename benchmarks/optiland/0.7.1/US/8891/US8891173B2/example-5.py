"""Zoom lens, 14 elements, 3.12 to 31.26 mm, f/1.85 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.16  # no value depends on it

POSITIONS = {  # d5, d13, d14, d20, d22, d27, d31
    1: (0.76, 32.2, 9.79, 1.89, 3.13, 2.5, 0.428135),
    2: (5.33, 16.67, 16.1, 2.32, 7.35, 2.49, 0.436237),
    3: (29.25, 1.71, 1.21, 13.0, 2.28, 2.82, 0.429707),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (-4.11855, -3.47729e-05, -1.83132e-07, -1.19784e-09, -1.23502e-10, -7.9177e-13),
    15: (-2.78522, 0.00015213, -5.03131e-07, 2.02356e-08, 1.38174e-10, -8.87037e-12),
    16: (3.35227, 0.000122604, 1.20989e-07, 1.1108e-08, -7.63185e-11, -2.55794e-12),
    21: (-85.4682, -3.90697e-05, 1.32877e-06, -2.37517e-07, -2.37318e-09, 5.18905e-10),
    22: (-0.995498, 0.000403442, -6.53274e-06, -1.90482e-07, 7.91243e-09, 3.70686e-10),
}  # fmt: skip


def rows(d5, d13, d14, d20, d22, d27, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (80.016, 1.5, 1.84666),  # 1
        (34.961, 6.24, 1.60311),
        (507.3, 0.2, None),
        (37.589, 2.74, 1.7859),
        (122.368, d5, None),  # 5
        (-1239.3, 0.9, 1.804),
        (8.462, 2.82, None),
        (55.043, 0.8, 1.7433),
        (27.169, 1.07, None),
        (-34.09, 0.8, 1.7859),  # 10
        (19.129, 0.3, None),
        (17.181, 2.0, 1.92286),
        (250.279, d13, None),
        (INF, d14, None),
        (13.137, 3.5, 1.58313),  # 15
        (-54.509, 4.99, None),
        (16.547, 0.5, 1.92286),
        (9.181, 1.78, None),
        (12.632, 2.46, 1.6968),
        (-24.098, d20, None),  # 20
        (-33.872, 0.5, 1.55332),
        (8.608, d22, None),
        (18.028, 1.32, 1.59282),
        (140.663, 0.3, None),
        (15.817, 0.5, 1.92286),  # 25
        (10.106, 2.92, 1.713),
        (-44.976, d27, None),
        (INF, 1.86, 1.51633),
        (INF, 1.15, None),
        (INF, 0.5, 1.49),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8891173B2/example-5")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
print(json.dumps(out))
