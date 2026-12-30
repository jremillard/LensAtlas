"""Zoom lens, 12 elements, 5.07 to 29.81 mm, f/3.96 to 6.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d8, d13, d16, d21, d23
    1: (0.3, 8.44, 6.14, 4.17, 3.5),
    2: (5.27, 3.48, 3.01, 8.8, 1.99),
    3: (8.41, 0.33, 0.3, 9.48, 4.03),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 9.85824e-05, 6.58595e-07, -8.10558e-09),
    10: (0.0, -0.000634676, -1.11374e-05, 0.0),
    15: (0.0, -0.0006233, -1.35901e-05, 0.0),
    17: (-0.3, -0.000425303, 2.0539e-05, 0.0),
    18: (0.0, 0.000911772, 2.30953e-05, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d21, d23):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (113.965, 0.5, 1.82115),  # 1
        (13.561, 1.9, None),
        (INF, 8.5, 1.883),
        (INF, 0.1, None),
        (28.21, 1.5, 1.497),  # 5
        (-21.607, 0.1, None),
        (21.753, 1.33, 1.6968),
        (-33.615, d8, None),
        (-29.517, 0.3, 1.8061),
        (5.594, 1.09, None),  # 10
        (-38.904, 0.5, 1.7725),
        (7.621, 1.2, 1.92286),
        (49.043, d13, None),
        (INF, 0.5, None),
        (5.642, 0.89, 1.52542),  # 15
        (11.5, d16, None),
        (6.552, 3.11, 1.497),
        (-9.612, 0.2, None),
        (6.397, 1.34, 1.58144),
        (17849.043, 0.5, 1.80518),  # 20
        (4.181, d21, None),
        (-10.0, 0.5, 1.84666),
        (-24.983, d23, None),
        (50.0, 1.44, 1.834),
        (-15.0, 0.3, None),  # 25
        (INF, 1.55, 1.51633),
        (INF, 0.34, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8599491B2/example-3")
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
print(json.dumps(out))
