"""Zoom lens, 12 elements, 4.63 to 110 mm, f/3.11 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d11, d19, d22
    1: (0.94, 14.75, 7.22, 2.78),
    2: (16.2, 3.73, 7.46, 11.83),
    3: (26.62, 0.48, 34.65, 4.91),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.00557886, -8.88296e-05, -1.90185e-06, 2.67477e-07, -5.0502e-09),
    7: (0.0884203, -7.78893e-05, 2.12481e-05, -1.56802e-06, 8.39696e-08),
    13: (-0.32069, -0.000228541, 1.05204e-05, -6.69298e-07, 5.79791e-08),
    14: (-14.3667, 7.08432e-05, 6.75386e-06, 3.44794e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (54.692, 0.82, 1.85478),  # 1
        (29.862, 3.6, 1.497),
        (-318.141, 0.05, None),
        (26.991, 2.9, 1.713),
        (105.366, d5, None),  # 5
        (-590.002, 0.4, 1.85135),
        (6.604, 2.4, None),
        (-13.0, 0.3, 1.7725),
        (13.0, 0.17, None),
        (10.74, 1.4, 1.95906),  # 10
        (79.954, d11, None),
        (INF, -0.2, None),
        (6.255, 1.6, 1.6935),
        (-43.194, 0.05, None),
        (5.805, 1.4, 1.60311),  # 15
        (28.065, 0.3, 2.001),
        (4.3, 0.5, None),
        (24.758, 1.0, 1.883),
        (1095.879, d19, None),
        (14.97, 2.8, 1.7725),  # 20
        (-23.727, 0.4, 1.92286),
        (-73.845, d22, None),
        (INF, 0.8, 1.51633),
        (INF, 0.91, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9470878B2/embodiment-4")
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
