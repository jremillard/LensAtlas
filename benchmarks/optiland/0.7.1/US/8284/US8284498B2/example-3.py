"""Zoom lens, 12 elements, 4.37 to 84.7 mm, f/1.85 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d13, d14, d20, d23
    1: (1.0, 27.9, 9.16, 5.2, 6.0),
    2: (19.96, 8.94, 2.4, 5.99, 11.97),
    3: (26.72, 2.18, 2.24, 12.61, 5.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-1.15201, 2.01901e-05, -1.58643e-07, -9.01539e-10),
    19: (4.09719, -0.000196998, -2.35577e-06, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (58.055, 1.35, 1.84666),  # 1
        (30.837, 6.05, 1.60311),
        (-316.361, 0.18, None),
        (26.91, 3.4, 1.6968),
        (69.58, d5, None),  # 5
        (136.315, 0.7, 1.883),
        (7.214, 3.16, None),
        (-50.295, 0.6, 1.8061),
        (35.547, 0.9, None),
        (-26.926, 0.6, 1.804),  # 10
        (61.991, 0.08, None),
        (19.958, 1.88, 1.92286),
        (-60.936, d13, None),
        (INF, d14, None),
        (10.411, 3.48, 1.58313),  # 15
        (-39.102, 5.2, None),
        (-158.764, 0.6, 1.80518),
        (8.539, 0.44, None),
        (13.856, 2.34, 1.58313),
        (-75.807, d20, None),  # 20
        (15.612, 2.33, 1.6968),
        (-43.92, 1.0, 1.84666),
        (-51.313, d23, None),
        (INF, 0.31, 1.544),
        (INF, 1.0, 1.514),  # 25
        (INF, 0.26, 1.544),
        (INF, 0.31, 1.544),
        (INF, 1.15, None),
        (INF, 0.5, 1.49),
        (INF, 0.48, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8284498B2/example-3")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
print(json.dumps(out))
