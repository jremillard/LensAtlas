"""Zoom lens, 11 elements, 6.48 to 74.82 mm, f/2 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d11, d12, d18, d19, d22
    1: (0.8, 24.46, 9.2, 1.16, 1.79, 10.1),
    2: (14.54, 8.43, 6.47, 2.61, 2.71, 13.25),
    3: (26.06, 3.0, 1.62, 4.29, 9.78, 5.97),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (-1.0569, -8.59213e-05, 0.000194658, -0.000101902, 3.70503e-05, -6.93498e-06, 5.70955e-07, 0.0, -1.88292e-09),
}  # fmt: skip


def rows(d5, d11, d12, d18, d19, d22):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (66.915, 1.5, 1.84666),  # 1
        (37.905, 4.99, 1.497),
        (-113.17, 0.2, None),
        (28.084, 3.16, 1.6968),
        (67.192, d5, None),  # 5
        (52.399, 0.9, 1.83481),
        (12.495, 4.3, None),
        (-24.582, 0.75, 1.60311),
        (12.239, 1.68, None),
        (15.234, 1.7, 1.92286),  # 10
        (32.149, d11, None),
        (INF, d12, None),
        (9.641, 3.33, 1.58313),
        (69.685, 3.91, None),
        (15.555, 0.7, 2.105),  # 15
        (8.975, 1.23, None),
        (42.529, 1.42, 1.84666),
        (-326.495, d18, None),
        (INF, d19, None),
        (15.442, 0.8, 1.84666),  # 20
        (9.959, 2.83, 1.804),
        (568.997, d22, None),
        (INF, 1.0, 1.51633),
        (INF, 1.5, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8390936B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
print(json.dumps(out))
