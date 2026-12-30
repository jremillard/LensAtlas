"""Zoom lens, 7 elements, 3.768 to 10.589 mm, f/3.07 to 5.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.19  # no value depends on it

POSITIONS = {  # d4, d8, d13
    1: (0.95, 7.6, 2.0),
    2: (2.603, 2.687, 5.26),
    3: (0.96, 1.229, 8.361),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (2.629552, -0.0004002115, 2.448554e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.516406, -1.343998e-05, -3.875597e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-83.67098, -0.001835176, -4.884153e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (33.59298, -0.003314266, -8.647007e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-0.7856643, 0.002165646, 0.0002123357, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-3.363625, 0.0004000477, 0.0001639557, 6.355054e-05, 4.548889e-07, 0.0, 0.0, 0.0),
    13: (0.9898369, 0.004940749, 0.001217016, 6.793014e-05, -3.268747e-05, -2.969065e-05, -1.586147e-05, -1.882039e-06),
    14: (-4.634063, -0.001656245, 0.000789063, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (-7.924586, -0.00509076, 0.0008182567, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d13):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (15.0, 0.7, 1.5247),  # 1
        (6.2, 1.9, None),
        (INF, 6.5, 1.6142),
        (-34.0, d4, None),
        (25.446, 1.0, 1.6142),  # 5
        (-32.666, 0.35, None),
        (-5.622, 0.5, 1.618),
        (22.667, d8, None),
        (INF, 0.104, None),
        (2.451, 1.6, 1.497),  # 10
        (-8.507, 0.1, None),
        (6.878, 0.52, 1.585),
        (2.677, d13, None),
        (-9.017, 0.9, 1.5247),
        (-6.645, 0.32, None),  # 15
        (INF, 0.3, 1.51633),
        (INF, 4.0682, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8711488B2/example-2")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
