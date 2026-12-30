"""Zoom lens, 11 elements, 5.14 to 24.51 mm, f/4 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.26  # no value depends on it

POSITIONS = {  # d7, d12, d13, d21, d23
    1: (1.12, 8.16, 8.77, 2.52, 3.1),
    2: (5.81, 3.47, 6.15, 4.54, 3.7),
    3: (8.48, 0.8, 0.8, 10.02, 3.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -4.04877e-05, 1.17594e-06, -4.20151e-08, -4e-11),
    6: (0.0, 0.000115115, 1.18439e-06, -4.55462e-08, 1.18997e-10),
    8: (0.0, 0.000158891, -1.91633e-06, 6.27648e-07, -3.41665e-08),
    9: (0.0, -0.000190101, 2.59346e-06, 1.21485e-06, -8.98299e-08),
    14: (0.0, -0.000527234, -4.08459e-06, 9.62597e-08, -4.65881e-09),
    15: (0.0, 0.000380829, -3.07648e-06, 1.09869e-07, 0.0),
    22: (0.0, 2.20237e-05, 1.52942e-06, -9.3528e-08, 0.0),
}  # fmt: skip


def rows(d7, d12, d13, d21, d23):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (42.373, 0.7, 2.00069),  # 1
        (10.1, 2.7, None),
        (INF, 8.2, 1.84666),
        (INF, 0.2, None),
        (16.111, 2.7, 1.6779),  # 5
        (-12.76, -0.5, None),
        (INF, d7, None),
        (-11.018, 0.7, 1.8208),
        (17.781, 0.56, None),
        (-586.373, 1.92, 1.92286),  # 10
        (-9.788, 0.51, 1.883),
        (1453.722, d12, None),
        (INF, d13, None),
        (6.812, 2.93, 1.497),
        (-10.462, 0.2, None),  # 15
        (12.605, 3.1, 1.497),
        (-9.49, 0.51, 1.57501),
        (14.908, 0.59, None),
        (15.291, 0.5, 1.90366),
        (4.2, 2.02, 1.48749),  # 20
        (5.698, d21, None),
        (13.577, 2.14, 1.53071),
        (-31.289, d23, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),  # 25
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8243183B2/example-12")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
print(json.dumps(out))
