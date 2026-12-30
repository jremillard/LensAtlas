"""Zoom lens, 24 elements, 24.3 to 294.97 mm, f/4.1 to 5.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d16, d17, d18, d26, d33, d43
    1: (2.74, 25.02, 10.5, 25.99, 0.8, 27.07, 38.9),
    2: (35.01, 10.1, 0.5, 1.72, 9.04, 4.17, 92.94),
    3: (94.48, 0.5, 0.5, 0.5, 10.11, 1.0, 101.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.32893e-05, -4.11485e-08, 7.29666e-11, -6.50838e-14),
    7: (0.0, 7.30571e-06, 3.37954e-08, -2.01056e-10, 1.1591e-12),
    8: (0.0, -4.67021e-06, 8.01979e-09, 2.22302e-11, 1.40305e-13),
    26: (0.0, 2.72281e-06, -3.68196e-09, 1.11205e-11, -2.32863e-14),
}  # fmt: skip


def rows(d5, d16, d17, d18, d26, d33, d43):
    """Surfaces 1 to 43: radius, thickness, index."""
    return [
        (282.762, 2.0, 1.83481),  # 1
        (81.668, 8.92, 1.497),
        (-586.894, 0.15, None),
        (82.401, 6.59, 1.59522),
        (1002.091, d5, None),  # 5
        (-118.848, 1.6, 1.883),
        (24.522, 7.53, None),
        (-41.458, 1.3, 1.883),
        (69.724, 3.09, 1.85478),
        (-361.767, 0.15, None),  # 10
        (1189.953, 4.16, 1.72047),
        (-35.865, 1.86, None),
        (-22.324, 1.2, 1.59522),
        (-55.563, 0.15, None),
        (624.717, 2.81, 1.8),  # 15
        (-100.191, d16, None),
        (INF, d17, None),
        (INF, d18, None),
        (79.83, 4.71, 1.51633),
        (-92.794, 0.15, None),  # 20
        (65.5, 6.86, 1.51823),
        (-47.641, 1.5, 2.001),
        (-96.955, 0.15, None),
        (38.719, 1.5, 1.90366),
        (23.224, 8.29, 1.58313),  # 25
        (-131.543, d26, None),
        (-852.531, 1.1, 1.883),
        (81.384, 1.76, None),
        (-73.777, 1.1, 1.883),
        (61.571, 4.15, 1.84666),  # 30
        (-45.255, 0.42, None),
        (-70.767, 1.1, 1.883),
        (96.236, d33, None),
        (94.091, 6.36, 1.497),
        (-69.283, 0.15, None),  # 35
        (67.608, 1.9, 2.001),
        (30.69, 8.66, 1.59522),
        (-226.494, 0.15, None),
        (150.72, 1.8, 1.90366),
        (23.257, 11.35, 1.68893),  # 40
        (-74.361, 1.01, None),
        (-49.134, 1.8, 1.883),
        (-197.633, d43, None),  # 43
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9575391B2/table-2")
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
