"""Zoom lens, 10 elements, 5.086 to 58.787 mm, f/3.258 to 6.300. Optiland 0.7.1.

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
    1: (0.3, 13.237, 3.16, 4.55),
    2: (9.415, 6.404, 13.833, 3.895),
    3: (19.652, 2.361, 17.433, 4.061),
    4: (20.551, 1.597, 17.752, 3.912),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 8.62567e-06, -7.6508e-09, -7.4937e-12, 2.263e-13, -1.4664e-15),
    6: (0.0, -0.00123855, 1.19059e-05, 1.01518e-07, 1.1829e-08, -2.1783e-10),
    7: (0.0, -0.00220526, 1.4614e-05, 3.55363e-07, 0.0, 0.0),
    8: (0.0, -0.00117262, 1.4614e-05, 3.55363e-07, 0.0, 0.0),
    12: (0.0, -0.000517903, -2.08079e-05, 1.26882e-06, -1.3067e-07, 4.8714e-09),
    13: (0.0, 0.000194464, -1.0852e-05, 2.133e-06, -2.6027e-07, 1.0872e-08),
    16: (0.0, 0.000534119, 2.65221e-05, 5.33697e-07, 0.0, 0.0),
    17: (0.0, -2.41581e-06, -8.5746e-07, 0.0, 0.0, 0.0),
    18: (0.0, -5.48318e-05, -1.48866e-06, 1.1e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d10, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (20.8145, 0.9, 1.92286),  # 1
        (16.5877, 3.8, 1.59201),
        (-225.6054, d3, None),
        (69.9769, 0.8, 1.883),
        (6.0251, 3.0241, None),  # 5
        (863.6638, 0.7, 1.7425),
        (6.6265, 0.8451, 1.63387),
        (15.2235, 0.3, None),
        (11.6966, 1.79, 1.92286),
        (21.5616, d10, None),  # 10
        (INF, -0.1, None),
        (6.0023, 3.32, 1.59201),
        (-13.8703, 0.14, None),
        (7.1798, 1.88, 1.497),
        (-8.1988, 0.39, 1.61293),  # 15
        (3.9435, d16, None),
        (104006.0363, 2.72, 1.53071),
        (-10.9002, d18, None),
        (INF, 0.3, 1.51633),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.41, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8284496B2/lens-table-6")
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
