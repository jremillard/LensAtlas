"""Zoom lens, 13 elements, 5.15 to 40.03 mm, f/2.87 to 4.74. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d14, d21, d24
    1: (0.9, 24.19, 11.1, 6.0, 9.66),
    2: (18.38, 8.52, 2.55, 13.74, 15.68),
    3: (36.34, 1.7, 0.9, 27.11, 7.08),
    4: (2.98, 17.48, 8.92, 8.75, 10.59),
    5: (28.34, 4.76, 0.9, 15.53, 17.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (1.62671, -0.000165451, -1.30791e-06, -2.64512e-08, -5.84379e-10),
}  # fmt: skip


def rows(d5, d13, d14, d21, d24):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (84.274, 2.0, 1.8061),  # 1
        (32.475, 6.2, 1.497),
        (-431.509, 0.2, None),
        (33.415, 3.6, 1.6968),
        (180.027, d5, None),  # 5
        (64.172, 1.0, 1.883),
        (11.733, 1.9, None),
        (29.308, 0.85, 1.83481),
        (9.447, 3.3, None),
        (-36.24, 0.8, 1.834),  # 10
        (57.884, 0.2, None),
        (19.186, 2.25, 1.92286),
        (-416.054, d13, None),
        (INF, d14, None),
        (12.148, 3.0, 1.6935),  # 15
        (847.526, 3.0, None),
        (63.798, 0.9, 1.64769),
        (14.183, 0.5, None),
        (27.624, 0.7, 2.0033),
        (8.242, 2.4, 1.744),  # 20
        (-47.263, d21, None),
        (20.094, 2.7, 1.7725),
        (-15.105, 0.6, 1.8061),
        (286.339, d24, None),
        (INF, 1.0, 1.51633),  # 25
        (INF, 0.5, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7961403B2/example-3")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_5"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
print(json.dumps(out))
