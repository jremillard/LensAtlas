"""Zoom lens, 13 elements, 5.12 to 97.51 mm, f/2.87 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d13, d14, d24, d26, d28
    1: (0.7, 20.75, 7.85, 4.38, 6.48, 1.005979),
    2: (17.17, 7.38, 3.95, 3.15, 12.79, 1.01144),
    3: (33.58, 1.99, 1.09, 23.66, 5.06, 1.020066),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.752773, -0.000116164, 4.0844e-07, -8.49947e-08, 2.12024e-09),
}  # fmt: skip


def rows(d5, d13, d14, d24, d26, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (67.094, 1.8, 1.8061),  # 1
        (31.683, 6.25, 1.497),
        (-370.584, 0.2, None),
        (29.958, 4.1, 1.60311),
        (132.718, d5, None),  # 5
        (74.017, 1.0, 1.883),
        (11.68, 2.1, None),
        (28.702, 0.8, 1.883),
        (8.086, 3.6, None),
        (-22.265, 0.7, 1.8061),  # 10
        (65.869, 0.2, None),
        (19.756, 2.4, 1.92286),
        (-66.184, d13, None),
        (INF, d14, None),
        (8.855, 3.2, 1.58313),  # 15
        (-21.744, 2.74, None),
        (71.03, 0.7, 1.8061),
        (8.465, 0.5, None),
        (14.132, 0.7, 2.00069),
        (7.007, 2.7, 1.71999),  # 20
        (-29.089, 0.4, None),
        (-68.175, 0.7, 1.6968),
        (34.073, 0.3, None),
        (INF, d24, None),
        (15.607, 1.8, 1.58313),  # 25
        (-1661.846, d26, None),
        (INF, 1.0, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7990624B2/example-3")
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
print(json.dumps(out))
