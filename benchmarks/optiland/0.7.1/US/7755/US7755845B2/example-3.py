"""Zoom lens, 11 elements, 3.37 to 133.14 mm, f/1.65 to 5.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.17  # no value depends on it

POSITIONS = {  # d7, d12, d15, d20, d26
    1: (0.53, 26.78, 12.18, 10.95, 1.171833),
    2: (20.83, 6.48, 8.28, 14.84, 1.177038),
    3: (25.9, 1.4, 21.62, 1.5, 1.22266),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-3.259, -0.0002098, 0.0, 0.0, 0.0),
    15: (263000.0, -0.0001921, 8.548e-07, 0.0, 0.0),
    16: (-2.213, -1.787e-05, 2.311e-07, -7.668e-09, 7.3e-11),
    17: (34.54, 6.617e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d15, d20, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (91.145, 1.7, 1.84666),  # 1
        (37.812, 5.2, 1.51633),
        (-1579.582, 0.2, None),
        (39.279, 3.76, 1.51633),
        (488.34, 0.2, None),  # 5
        (26.082, 2.87, 1.6968),
        (55.834, d7, None),
        (47.213, 0.7, 2.0006),
        (6.2, 3.49, None),
        (-20.205, 0.6, 1.6935),  # 10
        (7.195, 2.96, 1.92286),
        (63.59, d12, None),
        (INF, 0.61, None),
        (44.069, 2.7, 1.58313),
        (2684.252, d15, None),  # 15
        (15.178, 2.7, 1.58313),
        (-57.162, 0.35, None),
        (151.323, 0.6, 1.84666),
        (13.724, 3.31, 1.60311),
        (-17.477, d20, None),  # 20
        (INF, 0.3, 1.514),
        (INF, 1.51, None),
        (INF, 0.8, 1.544),
        (INF, 0.6, None),
        (INF, 0.7, 1.49),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7755845B2/example-3")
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
print(json.dumps(out))
