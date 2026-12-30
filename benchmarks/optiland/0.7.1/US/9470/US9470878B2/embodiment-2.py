"""Zoom lens, 11 elements, 4.6 to 98 mm, f/3.23 to 7.1. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d17, d20
    1: (0.93, 16.88, 8.71, 2.05),
    2: (13.67, 5.02, 5.88, 9.79),
    3: (22.36, 0.43, 26.42, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (5342.63, -2.0648e-05, 5.25368e-07, 6.34498e-08, -2.15677e-09),
    7: (0.0417379, -2.64028e-05, 1.12311e-05, 1.28046e-07, 6.42672e-09),
    13: (-0.417957, -0.000259838, 2.92481e-05, -4.08923e-07, 1.14646e-08),
    14: (-2.80658, 0.000100177, 4.3757e-05, -1.42559e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (40.461, 0.82, 1.85478),  # 1
        (22.944, 3.6, 1.497),
        (254.593, 0.05, None),
        (23.445, 2.9, 1.7725),
        (90.522, d5, None),  # 5
        (419.262, 0.4, 1.85135),
        (5.82, 2.9, None),
        (-17.299, 0.3, 1.804),
        (17.299, 0.17, None),
        (11.783, 1.4, 1.95906),  # 10
        (84.857, d11, None),
        (INF, -0.2, None),
        (6.536, 1.6, 1.76802),
        (-29.454, 0.05, None),
        (6.013, 1.4, 1.713),  # 15
        (15.587, 0.3, 2.00069),
        (4.008, d17, None),
        (11.73, 2.35, 1.63854),
        (-13.615, 0.4, 1.85026),
        (-76.48, d20, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.24, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9470878B2/embodiment-2")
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
