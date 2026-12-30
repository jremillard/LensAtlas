"""Zoom lens, 12 elements, 5 to 49 mm, f/4.31 to 7.21. Optiland 0.7.1.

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
    1: (0.34, 9.12, 8.32, 1.77, 6.94),
    2: (5.54, 3.92, 3.85, 8.76, 4.45),
    3: (9.16, 0.3, 0.47, 9.67, 6.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 9.13348e-05, 1.43222e-07, -9.18067e-10, 0.0),
    10: (0.0, -0.000666705, -3.13125e-05, -2.13641e-07, 2.52527e-07),
    15: (-1.004, 2.68471e-05, 0.0, 0.0, 0.0),
    17: (0.0, -0.000316813, -2.84537e-06, 2.10723e-07, 0.0),
    18: (0.0, 0.000147368, 1.65817e-05, 0.0, 0.0),
    21: (0.0, 0.00208213, 6.78512e-05, 1.85266e-06, 1.00078e-06),
    25: (0.0, 0.00138985, -2.00951e-05, 2.97973e-07, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d21, d23):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (INF, 0.6, 1.82115),  # 1
        (16.412, 1.9, None),
        (INF, 8.4, 1.883),
        (INF, 0.1, None),
        (44.886, 1.9, 1.497),  # 5
        (-15.759, 0.1, None),
        (12.511, 1.79, 1.57967),
        (-95.8, d8, None),
        (-47.44, 0.5, 1.8061),
        (4.491, 1.2, None),  # 10
        (-11.015, 0.5, 1.7725),
        (7.975, 1.1, 1.92286),
        (-146.256, d13, None),
        (INF, 0.5, None),
        (7.498, 0.94, 1.6935),  # 15
        (18.054, d16, None),
        (5.066, 1.9, 1.497),
        (-21.38, 1.5, None),
        (20.244, 1.14, 1.5927),
        (-8.488, 0.5, 1.82115),  # 20
        (9.236, d21, None),
        (-15.848, 0.5, 1.8061),
        (215.413, d23, None),
        (27.931, 2.47, 1.51),
        (-6.937, 0.3, None),  # 25
        (INF, 1.55, 1.51633),
        (INF, 0.34, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8599491B2/example-4")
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
