"""Zoom lens, 17 elements, 28.84 to 135.75 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d14, d23, d26
    1: (1.29, 27.49, 20.53, 2.22, 8.43),
    2: (16.93, 11.85, 3.2, 9.89, 18.09),
    3: (27.36, 1.42, 1.48, 13.2, 16.51),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-1146.06, -1.02976e-05, -2.22596e-08, 1.26231e-10),
    9: (-62.0313, 1.14241e-05, -1.02917e-07, 3.59303e-10),
    15: (-3.71847, 1.79718e-05, -1.59768e-08, 3.34977e-11),
    16: (8848.37, 5.91108e-06, 4.03205e-09, -3.38122e-12),
    23: (-135.747, -2.15076e-06, 6.31244e-09, -6.12543e-12),
    26: (0.601659, -6.89564e-07, -5.07807e-09, -2.89983e-11),
    27: (9.82181, 3.9829e-06, -7.92793e-09, 1.13422e-11),
    28: (-0.980478, 8.99386e-07, -1.32904e-08, 2.27873e-11),
}  # fmt: skip


def rows(d5, d13, d14, d23, d26):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (211.327, 1.98, 1.8),  # 1
        (68.684, 8.92, 1.53775),
        (-173.418, 0.2, None),
        (45.678, 5.11, 1.60311),
        (192.413, d5, None),  # 5
        (933.115, 1.15, 1.83481),
        (24.144, 4.38, None),
        (198.015, 0.98, 1.58313),
        (58.478, 4.04, None),
        (-29.386, 0.92, 1.53775),  # 10
        (252.0, 0.2, None),
        (76.644, 2.37, 1.95906),
        (-369.223, d13, None),
        (INF, d14, None),
        (27.994, 4.86, 1.58313),  # 15
        (1567.023, 5.04, None),
        (77.433, 2.0, 1.80518),
        (28.319, 0.82, None),
        (36.828, 5.95, 1.497),
        (-46.615, 4.72, None),  # 20
        (39.766, 1.12, 1.85896),
        (31.064, 4.88, 1.55332),
        (-168.214, d23, None),
        (-548.321, 3.2, 1.95906),
        (-38.2, 0.92, 1.85135),  # 25
        (28.212, d26, None),
        (77.214, 7.01, 1.497),
        (-45.551, 1.56, None),
        (-115.332, 6.61, 1.48749),
        (-25.286, 1.28, 1.8919),  # 30
        (-97.474, 22.49, None),
        (INF, 5.0, 1.51633),
        (INF, 2.0, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11099365B2/embodiment-1")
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
# From surface 31, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[30:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 31, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[30:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 31, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[30:-1])
print(json.dumps(out))
