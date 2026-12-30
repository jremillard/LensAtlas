"""Zoom lens, 7 elements, 4.69 to 21.6 mm, f/2.64 to 5.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d13, d15, d17
    1: (23.7997, 3.56156, 4.28378, 0.501431),
    2: (5.9302, 13.08414, 3.81077, 0.510711),
    3: (1.86773, 23.53292, 2.41208, 0.530874),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.18448, 0.000884631, -2.99072e-06, -7.3568e-10, 8.07336e-10),
    8: (0.41329, -0.000207296, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (25.755, 1.8, 1.882997),  # 1
        (6.1, 3.21, None),
        (10.149, 1.75, 1.92286),
        (14.786, d4, None),
        (INF, 0.4, None),  # 5
        (8.357, 1.5, 1.48749),
        (46.396, 0.1, None),
        (6.844, 2.5, 1.83),
        (-15.99, 0.15, None),
        (-11.679, 1.05, 1.834),  # 10
        (4.846, 0.7, None),
        (29.45, 1.3, 1.83),
        (-24.852, d13, None),
        (18.994, 1.2, 1.83),
        (1030.417, d15, None),  # 15
        (INF, 1.0, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7738183B2/example-2")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
print(json.dumps(out))
