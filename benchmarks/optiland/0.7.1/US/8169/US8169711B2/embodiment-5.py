"""Zoom lens, 12 elements, 4.4 to 86.13 mm, f/2.85 to 5.41. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d15, d22, d24, d26, d28
    1: (0.7, 31.32, 3.74, 2.17, 4.31, 6.21, 0.994343),
    2: (23.51, 10.24, 1.5, 4.59, 2.92, 13.33, 0.984737),
    3: (62.17, 1.53, 1.5, 5.45, 25.85, 8.71, 1.001036),
    4: (4.61, 24.26, 2.92, 2.66, 4.31, 7.33, 1.002864),
    5: (47.46, 3.4, 1.55, 5.22, 4.92, 19.24, 0.98845),
    6: (60.69, 1.5, 1.68, 5.21, 18.74, 13.37, 0.988236),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-1.34841, 0.000102225, 2.58085e-07, 4.57761e-09),
    17: (33.6394, 7.5165e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d15, d22, d24, d26, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (108.712, 1.6, 1.8061),  # 1
        (47.557, 4.4, 1.497),
        (3130.394, 0.2, None),
        (49.171, 3.5, 1.63854),
        (260.112, d5, None),  # 5
        (73.003, 1.0, 1.883),
        (8.761, 2.5, None),
        (24.738, 0.8, 1.883),
        (12.16, 2.7, None),
        (-26.193, 0.7, 1.83481),  # 10
        (1132.75, 0.2, None),
        (20.45, 2.0, 1.94595),
        (1069.346, d13, None),
        (INF, 0.0, None),
        (INF, d15, None),  # 15
        (9.088, 3.0, 1.58313),
        (-95.386, 2.26, None),
        (25.376, 0.7, 1.84666),
        (8.716, 0.5, None),
        (16.452, 2.0, 1.48749),  # 20
        (-17.657, 0.3, None),
        (INF, d22, None),
        (103.328, 1.0, 1.48749),
        (23.001, d24, None),
        (18.25, 2.0, 1.48749),  # 25
        (202.492, d26, None),
        (INF, 1.0, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8169711B2/embodiment-5")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_5"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_6"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
print(json.dumps(out))
