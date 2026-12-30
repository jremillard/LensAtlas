"""Zoom lens, 13 elements, 3.605 to 101.927 mm, f/1.47 to 3.8. Optiland 0.7.1.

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
    1: (0.65, 28.454, 9.434, 5.42),
    2: (23.034, 6.07, 3.216, 11.638),
    3: (27.182, 1.923, 11.927, 2.927),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -8.48e-05, -8.63e-08, -3.89e-09, 7.69e-12),
    21: (0.0, -6.72e-05, -1.2e-06, 1.2e-07, -2.86e-09),
}  # fmt: skip


def rows(d7, d14, d20, d23):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (100.456, 1.4, 1.8),  # 1
        (34.99, 7.27, 1.497),
        (-688.313, 0.2, None),
        (38.585, 4.5, 1.497),
        (229.88, 0.15, None),  # 5
        (30.028, 3.5, 1.6968),
        (82.507, d7, None),
        (57.351, 0.8, 1.883),
        (6.026, 3.711, None),
        (-15.163, 0.6, 1.883),  # 10
        (62.603, 0.15, None),
        (15.23, 3.52, 1.84666),
        (-15.23, 0.6, 1.7725),
        (40.337, d14, None),
        (INF, 0.35, None),  # 15
        (11.975, 3.79, 1.68997),
        (-88.107, 0.15, None),
        (14.11, 1.83, 1.58913),
        (34.296, 0.88, 1.8),
        (8.931, d20, None),  # 20
        (13.882, 4.2, 1.58913),
        (-8.093, 1.22, 1.84666),
        (-14.623, d23, None),
        (INF, 2.41, 1.51633),
        (INF, 2.811, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9557541B2/embodiment-4")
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
