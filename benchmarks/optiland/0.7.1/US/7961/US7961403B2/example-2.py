"""Zoom lens, 11 elements, 5.52 to 11.27 mm, f/3.6 to 4.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d11, d19, d21, d23
    1: (0.6, 22.86, 1.84, 2.23, 8.36),
    2: (14.78, 7.16, 2.13, 2.09, 14.7),
    3: (23.86, 2.0, 2.82, 10.22, 8.43),
    4: (20.28, 3.74, 2.5, 3.56, 14.5),
    5: (8.1, 12.95, 1.9, 2.8, 11.69),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.82414, -4.18452e-05, -3.86514e-07, 2.43674e-08),
}  # fmt: skip


def rows(d5, d11, d19, d21, d23):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (39.323, 1.2, 1.84666),  # 1
        (22.95, 4.5, 1.6968),
        (166.497, 0.2, None),
        (31.714, 2.5, 1.713),
        (93.247, d5, None),  # 5
        (-559.441, 1.0, 1.834),
        (6.763, 2.9, None),
        (-24.286, 0.6, 1.7725),
        (19.578, 0.2, None),
        (12.694, 1.9, 1.92286),  # 10
        (79.126, d11, None),
        (INF, 1.75, None),
        (8.842, 1.9, 1.58313),
        (-48.359, 4.0, None),
        (28.901, 0.5, 1.84666),  # 15
        (8.059, 0.3, None),
        (16.07, 1.4, 1.51633),
        (-35.157, 1.0, None),
        (INF, d19, None),
        (-64.639, 0.55, 1.48749),  # 20
        (-247.351, d21, None),
        (13.891, 2.0, 1.60311),
        (-1228.224, d23, None),
        (INF, 1.0, 1.49831),
        (INF, 0.5, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7961403B2/example-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_5"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
print(json.dumps(out))
