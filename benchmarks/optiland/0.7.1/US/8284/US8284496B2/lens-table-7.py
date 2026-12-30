"""Zoom lens, 10 elements, 5.086 to 58.890 mm, f/3.206 to 6.300. Optiland 0.7.1.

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
    1: (0.3, 15.568, 3.145, 4.506),
    2: (8.174, 7.186, 14.373, 3.9),
    3: (19.085, 2.437, 17.296, 4.609),
    4: (19.938, 1.78, 18.074, 3.866),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 8.21105e-06, -2.71619e-09, -7.4937e-12, 2.263e-13, -1.4664e-15),
    6: (0.0, -0.000504493, 1.29174e-05, -2.29383e-07, 1.1829e-08, -2.1783e-10),
    7: (0.0, -0.00207755, 1.23964e-05, -4.35883e-08, 0.0, 0.0),
    8: (0.0, -0.000431903, 1.23964e-05, -4.35883e-08, 0.0, 0.0),
    12: (0.0, -0.00041339, -1.55189e-05, 1.26882e-06, -1.3067e-07, 4.8714e-09),
    13: (0.0, 0.000377763, -1.0852e-05, 2.133e-06, -2.6027e-07, 1.0872e-08),
    17: (0.0, -1.50949e-05, -8.5746e-07, 0.0, 0.0, 0.0),
    18: (0.0, -5.38393e-05, -2.22443e-06, 1.1e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d10, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (19.8397, 0.9, 1.94595),  # 1
        (16.4175, 3.8, 1.59201),
        (-1225.7535, d3, None),
        (105.5527, 0.8, 1.883),
        (6.4409, 3.1624, None),  # 5
        (5249.4851, 0.7, 1.76802),
        (6.3406, 0.85, 1.72151),
        (12.0206, 0.3, None),
        (9.8776, 1.79, 1.92286),
        (21.6457, d10, None),  # 10
        (INF, -0.1, None),
        (5.9463, 3.32, 1.59201),
        (-16.1041, 0.14, None),
        (6.7027, 1.88, 1.497),
        (-8.0019, 0.39, 1.61293),  # 15
        (3.6794, d16, None),
        (116072.0079, 2.72, 1.53071),
        (-11.0105, d18, None),
        (INF, 0.3, 1.51633),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.39, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8284496B2/lens-table-7")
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
