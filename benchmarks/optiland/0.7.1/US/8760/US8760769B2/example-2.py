"""Zoom lens, 5 elements, 4.485 to 17.467 mm, f/2.605 to 5.241. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d8, d13
    1: (1.0, 16.3, 3.2),
    2: (6.595, 3.727, 10.177),
    3: (3.17, 1.583, 15.747),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.3232422, 0.0001579793, -3.11378e-07, 3.276658e-09, 3.59564e-11, 0.0, 0.0, 0.0),
    2: (-0.05487345, 1.561082e-05, 3.196792e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-2.0, -0.0006620709, -2.401432e-05, -1.126251e-06, 3.272483e-08, 2.891937e-09, -1.845412e-11, 0.0),
    6: (0.5, -0.0009941032, -4.425167e-05, 3.365067e-07, 8.68514e-08, 0.0, 0.0, 0.0),
    10: (-0.7513911, 0.0008051168, -5.649812e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-0.1729905, 0.0, 2.246011e-07, 6.870985e-08, 2.600986e-08, 0.0, 0.0, 0.0),
    12: (-1.886715, 5.796865e-05, -3.768984e-07, -1.083125e-06, -2.964459e-07, 0.0, 0.0, 0.0),
    13: (0.9478743, 0.00130917, 0.00015306, -3.04622e-06, -2.988755e-07, 1.046141e-07, -1.838972e-09, -3.830619e-09),
}  # fmt: skip


def rows(d4, d8, d13):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (18.252, 0.8, 1.5247),  # 1
        (8.793, 5.13, None),
        (INF, 10.1, 1.713),
        (INF, d4, None),
        (15.773, 1.5, 1.585),  # 5
        (-143.706, 0.7, None),
        (-9.022, 0.7, 1.618),
        (21.266, d8, None),
        (INF, 0.15, None),
        (3.837, 2.4, 1.497),  # 10
        (-14.744, 0.07, None),
        (8.788, 0.7, 1.585),
        (4.171, d13, None),
        (INF, 0.3, 1.51633),
        (INF, 6.9336, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8760769B2/example-2")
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
