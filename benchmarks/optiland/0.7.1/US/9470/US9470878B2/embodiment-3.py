"""Zoom lens, 12 elements, 4.63 to 107 mm, f/3.13 to 7.1. Optiland 0.7.1.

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
    1: (0.89, 14.64, 7.04, 2.87),
    2: (16.12, 3.69, 7.35, 11.69),
    3: (26.6, 0.48, 33.89, 4.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-13970.5, 0.0, -2.50476e-06, 2.02767e-07, -3.64046e-09),
    7: (0.126654, -3.53172e-05, 1.92356e-05, -1.37625e-06, 6.70369e-08),
    13: (-0.351671, -0.000241334, 5.98944e-06, -1.19893e-06, 1.9939e-08),
    14: (4.98579, 4.10472e-05, 1.69715e-06, -6.96534e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (55.002, 0.82, 1.85478),  # 1
        (29.876, 3.6, 1.497),
        (-334.698, 0.05, None),
        (26.982, 2.9, 1.713),
        (106.737, d5, None),  # 5
        (-1094.207, 0.4, 1.85135),
        (6.594, 2.4, None),
        (-13.0, 0.3, 1.7725),
        (13.0, 0.17, None),
        (10.759, 1.4, 1.95906),  # 10
        (85.092, d11, None),
        (INF, -0.2, None),
        (6.278, 1.6, 1.6935),
        (-44.532, 0.05, None),
        (5.782, 1.4, 1.60311),  # 15
        (30.003, 0.3, 2.001),
        (4.3, 0.5, None),
        (24.279, 1.0, 1.883),
        (-1641.733, d19, None),
        (14.915, 2.8, 1.7725),  # 20
        (-23.489, 0.4, 1.92286),
        (-74.7, d22, None),
        (INF, 0.8, 1.51633),
        (INF, 0.9, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9470878B2/embodiment-3")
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
