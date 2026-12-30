"""Zoom lens, 13 elements, 5.12 to 119.63 mm, f/2.75 to 5.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d13, d14, d24, d26, d28
    1: (0.7, 24.81, 7.85, 4.39, 7.58, 1.004604),
    2: (15.45, 12.59, 4.64, 7.56, 11.05, 1.002257),
    3: (44.85, 2.88, 1.18, 27.58, 4.44, 1.033127),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.0830991, 1.64759e-05, 1.88717e-07, 1.53904e-09, 0.0),
    15: (-0.282137, -0.000146812, 3.6627e-07, -9.25941e-08, 2.12024e-09),
}  # fmt: skip


def rows(d5, d13, d14, d24, d26, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (76.853, 1.8, 1.8061),  # 1
        (37.763, 6.25, 1.497),
        (-701.616, 0.2, None),
        (36.812, 4.1, 1.60311),
        (146.181, d5, None),  # 5
        (30.428, 1.0, 1.883),
        (11.277, 2.1, None),
        (48.826, 0.8, 1.883),
        (8.394, 3.6, None),
        (-22.994, 0.7, 1.8061),  # 10
        (316.236, 0.2, None),
        (20.671, 2.4, 1.92286),
        (-91.802, d13, None),
        (INF, d14, None),
        (8.949, 3.2, 1.58313),  # 15
        (-28.863, 2.7, None),
        (80.993, 0.7, 1.8061),
        (8.343, 0.5, None),
        (13.373, 0.7, 2.00069),
        (7.527, 2.7, 1.71999),  # 20
        (-30.782, 0.4, None),
        (-61.127, 0.7, 1.6968),
        (40.314, 0.3, None),
        (INF, d24, None),
        (16.45, 1.8, 1.58313),  # 25
        (-242.919, d26, None),
        (INF, 1.0, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7990624B2/example-4")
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
print(json.dumps(out))
