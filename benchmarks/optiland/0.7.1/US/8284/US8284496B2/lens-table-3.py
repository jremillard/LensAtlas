"""Zoom lens, 10 elements, 5.096 to 58.771 mm, f/3.253 to 6.300. Optiland 0.7.1.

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
    1: (0.3, 14.832, 3.175, 4.535),
    2: (8.94, 6.916, 13.833, 3.895),
    3: (19.55, 2.281, 17.031, 4.518),
    4: (20.406, 1.6, 17.742, 3.922),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 8.22246e-06, -7.6508e-09, -7.4937e-12, 2.263e-13, -1.4664e-15),
    6: (0.0, -0.00165912, 2.92159e-05, -1.86409e-07, 1.1829e-08, -2.1783e-10),
    7: (0.0, -0.00262854, 3.59697e-05, -3.84445e-08, 0.0, 0.0),
    8: (0.0, -0.00155353, 3.59697e-05, -3.84445e-08, 0.0, 0.0),
    12: (0.0, -0.000428096, -1.14287e-05, 1.26882e-06, -1.3067e-07, 4.8714e-09),
    13: (0.0, 0.000452974, -1.0852e-05, 2.133e-06, -2.6027e-07, 1.0872e-08),
    17: (0.0, 4.15743e-06, -8.5746e-07, 0.0, 0.0, 0.0),
    18: (0.0, -5.47643e-05, -1.45284e-06, 1.1e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d10, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (20.8017, 0.9, 1.92286),  # 1
        (16.6932, 3.8, 1.59201),
        (-319.77, d3, None),
        (46.1252, 0.8, 1.883),
        (6.4033, 3.4783, None),  # 5
        (311235.9057, 0.7, 1.7425),
        (7.105, 0.5292, 1.63387),
        (13.6297, 0.3, None),
        (11.934, 1.79, 1.92286),
        (22.89, d10, None),  # 10
        (INF, -0.1, None),
        (6.2026, 3.32, 1.59201),
        (-14.1286, 0.14, None),
        (7.1625, 1.88, 1.497),
        (-10.2598, 0.39, 1.61293),  # 15
        (3.8991, d16, None),
        (63517.1399, 2.72, 1.53071),
        (-11.1448, d18, None),
        (INF, 0.3, 1.51633),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.41, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8284496B2/lens-table-3")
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
