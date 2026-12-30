"""Zoom lens, 12 elements, 4.63 to 45.45 mm, f/1.85 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d13, d15, d21, d24
    1: (1.01, 22.93, 6.4, 4.6, 5.87),
    2: (16.1, 7.84, 2.56, 4.42, 9.88),
    3: (21.46, 2.48, 2.25, 6.33, 8.29),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.866524, -1.99723e-06, 7.05266e-08, 6.79053e-10),
    20: (-0.41077, -2.43478e-05, 1.73933e-08, -1.14367e-11),
}  # fmt: skip


def rows(d5, d13, d15, d21, d24):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (53.041, 1.35, 1.84666),  # 1
        (27.668, 6.05, 1.60311),
        (-440.882, 0.18, None),
        (24.922, 3.45, 1.6968),
        (74.134, d5, None),  # 5
        (147.266, 0.7, 1.883),
        (7.285, 2.97, None),
        (-111.952, 0.6, 1.8061),
        (29.523, 1.22, None),
        (-25.404, 0.6, 1.804),  # 10
        (40.496, 0.27, None),
        (20.278, 1.94, 1.92286),
        (-54.086, d13, None),
        (INF, 0.0, None),
        (INF, d15, None),  # 15
        (10.402, 3.01, 1.58313),
        (-129.903, 4.39, None),
        (56.301, 0.6, 1.80518),
        (10.489, 0.59, None),
        (21.401, 2.23, 1.58313),  # 20
        (-36.073, d21, None),
        (13.79, 3.07, 1.6968),
        (-22.255, 1.1, 1.84666),
        (-236.089, d24, None),
        (INF, 0.19, 1.544),  # 25
        (INF, 0.26, 1.544),
        (INF, 0.8, 1.514),
        (INF, 0.19, 1.544),
        (INF, 1.0, None),
        (INF, 0.5, 1.49),  # 30
        (INF, 1.0, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8284498B2/example-1")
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
print(json.dumps(out))
