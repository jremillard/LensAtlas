"""Zoom lens, 9 elements, 9.99 to 30 mm, f/3.78 to 7.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.5  # no value depends on it

POSITIONS = {  # d6, d15, d19
    1: (32.5814, 15.5729, 0.500808),
    2: (8.8953, 26.864, 0.5015),
    3: (1.0, 38.1671, 0.502235),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.6705, -1.4385e-05, -3.3968e-07, 1.4085e-09, -2.4626e-12),
    2: (-0.9925, 0.00010188, -2.2274e-07, -3.1358e-09, 2.402e-11),
    11: (-0.6982, -3.1e-05, 9.3926e-07, -2.191e-08, 7.0187e-10),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (23.28, 1.3, 1.85135),  # 1
        (8.7, 9.0142, None),
        (-114.647, 1.6647, 1.6935),
        (46.2589, 0.1, None),
        (23.4802, 3.4348, 1.902),  # 5
        (86.7048, d6, None),
        (11.1533, 2.7, 1.816),
        (6.4045, 2.7, 1.60729),
        (22.207, 3.0, None),
        (INF, 0.7015, None),  # 10
        (10.9429, 2.6859, 1.5588),
        (13.6285, 1.0895, None),
        (85.4236, 2.7, 1.801),
        (10.0059, 2.4961, 1.603),
        (-19.9649, d15, None),  # 15
        (23.2917, 2.0, 1.48749),
        (21.6426, 3.0, None),
        (INF, 3.0, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7982965B2/example-3")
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
