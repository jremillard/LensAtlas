"""Zoom lens, 14 elements, 5.01 to 24.22 mm, f/1.85 to 2.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d13, d14, d20, d23, d26
    1: (1.0, 19.09, 16.2, 2.3, 4.2, 5.11),
    2: (15.99, 6.26, 6.25, 10.08, 7.46, 1.84),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.0703409, -4.17196e-05, 1.25612e-07, 1.28813e-10),
    16: (0.0, 8.5025e-05, 1.35345e-07, 0.0),
    23: (0.0, 5.64705e-05, -3.00301e-07, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23, d26):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (51.363, 1.3, 1.84666),  # 1
        (26.876, 5.48, 1.51633),
        (373.456, 0.15, None),
        (28.35, 3.36, 1.804),
        (113.03, d5, None),  # 5
        (75.075, 0.9, 1.883),
        (8.266, 3.32, None),
        (-355.074, 0.9, 1.83481),
        (23.046, 1.99, None),
        (-20.217, 0.8, 1.83481),  # 10
        (-80.125, 0.15, None),
        (30.788, 2.37, 1.94595),
        (-72.122, d13, None),
        (14.0, d14, None),
        (11.494, 3.76, 1.58313),  # 15
        (-52.395, 2.63, None),
        (31.034, 0.8, 1.84666),
        (9.854, 0.43, None),
        (12.493, 3.37, 1.48749),
        (-19.215, d20, None),  # 20
        (-22.257, 1.19, 1.84666),
        (-10.479, 0.7, 1.58313),
        (24.967, d23, None),
        (20.603, 3.09, 1.713),
        (-11.529, 0.8, 1.94595),  # 25
        (-26.77, d26, None),
        (INF, 1.94, 1.51633),
        (INF, 1.98, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8526117B2/example-2")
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
print(json.dumps(out))
