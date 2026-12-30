"""Zoom lens, 10 elements, 5.083 to 58.893 mm, f/3.245 to 6.300. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d3, d10, d16, d18
    1: (0.3, 13.255, 3.296, 4.16),
    2: (9.193, 6.212, 13.406, 4.16),
    3: (19.485, 2.378, 17.491, 4.16),
    4: (20.456, 1.598, 17.565, 4.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 8.35195e-06, -2.29098e-09, -7.4937e-12, 2.263e-13, -1.4664e-15),
    6: (0.0, -0.00137173, 3.18973e-05, -4.05423e-07, 1.1829e-08, -2.1783e-10),
    7: (0.0, -0.00283242, 3.8361e-05, -3.39659e-07, 0.0, 0.0),
    8: (0.0, -0.0013321, 3.8361e-05, -3.39659e-07, 0.0, 0.0),
    12: (0.0, -0.000424607, -1.37556e-05, 1.26882e-06, -1.3067e-07, 4.8714e-09),
    13: (0.0, 0.000480281, -1.0852e-05, 2.133e-06, -2.6027e-07, 1.0872e-08),
    17: (0.0, 0.000115108, -8.5746e-07, 0.0, 0.0, 0.0),
    18: (0.0, 6.41007e-05, -2.25212e-06, 1.1e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d10, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (19.9393, 0.9, 1.94595),  # 1
        (16.5045, 3.8, 1.59201),
        (-1023.5356, d3, None),
        (57.8193, 0.8, 1.883),
        (6.0512, 3.0813, None),  # 5
        (13937.0727, 0.7, 1.6935),
        (6.0041, 0.85, 1.63387),
        (12.3693, 0.3, None),
        (10.9029, 1.79, 1.92286),
        (19.3733, d10, None),  # 10
        (INF, -0.1, None),
        (5.9431, 3.32, 1.59201),
        (-14.3881, 0.14, None),
        (6.3074, 1.88, 1.497),
        (-8.0245, 0.39, 1.61293),  # 15
        (3.6314, d16, None),
        (34988.2749, 2.72, 1.53071),
        (-10.5779, d18, None),
        (INF, 0.3, 1.51633),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.41, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8284496B2/lens-table-5")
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
print(json.dumps(out))
