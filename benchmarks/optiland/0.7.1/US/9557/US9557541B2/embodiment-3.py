"""Zoom lens, 13 elements, 3.605 to 101.9 mm, f/1.41 to 3.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.18  # no value depends on it

POSITIONS = {  # d7, d14, d20, d23
    1: (0.65, 29.875, 7.026, 5.841),
    2: (24.705, 5.821, 3.226, 9.641),
    3: (28.649, 1.876, 11.567, 1.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -9.44e-05, 2.43e-07, -1.71e-08, 1.35e-10),
    21: (0.0, -0.000111, -1.56e-06, 1.03e-07, -2.26e-09),
}  # fmt: skip


def rows(d7, d14, d20, d23):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (172.96, 1.4, 1.8),  # 1
        (41.257, 7.57, 1.497),
        (-271.118, 0.2, None),
        (44.556, 4.69, 1.497),
        (-1138.7, 0.15, None),  # 5
        (28.439, 3.34, 1.6968),
        (64.0, d7, None),
        (54.584, 0.8, 1.883),
        (6.531, 3.167, None),
        (-17.954, 0.6, 1.883),  # 10
        (26.323, 1.133, None),
        (18.64, 2.94, 1.84666),
        (-18.64, 0.6, 1.7725),
        (700.0, d14, None),
        (INF, 0.35, None),  # 15
        (11.58, 3.96, 1.68997),
        (-78.58, 1.307, None),
        (19.911, 2.24, 1.58913),
        (230.8, 0.88, 1.8),
        (8.985, d20, None),  # 20
        (11.393, 4.02, 1.58913),
        (-8.193, 0.65, 1.84666),
        (-14.023, d23, None),
        (INF, 2.41, 1.51633),
        (INF, 2.2, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9557541B2/embodiment-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
