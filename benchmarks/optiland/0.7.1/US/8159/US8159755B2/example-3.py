"""Zoom lens, 8 elements, 4.8 to 23.06 mm, f/3.4 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d10, d13
    1: (16.26, 3.56, 1.91),
    2: (4.88, 8.19, 2.72),
    3: (0.15, 20.43, 2.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000370142, -5.24195e-06, 1.62108e-08, 0.0, 0.0),
    2: (-2.323, 0.00050496, 3.38435e-05, -8.47291e-07, 1.13025e-08, -1.90255e-10),
    3: (-1.594, -0.000599201, 2.5139e-05, -2.31343e-07, 0.0, 0.0),
    4: (-1.903, -0.000519246, 1.32864e-05, -1.75751e-07, 0.0, 0.0),
    6: (0.0, -0.000184377, 5.16691e-06, 5.70849e-08, 0.0, 0.0),
    9: (0.0, 0.00182713, 7.76894e-05, 1.4505e-05, 0.0, 0.0),
    14: (0.0, -0.00175207, 6.55286e-05, -6.75366e-06, 3.32586e-07, 0.0),
    15: (0.0, 0.00100598, -0.000195585, 6.91879e-06, -7.38228e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d13):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-35.617, 0.8, 1.85135),  # 1
        (6.301, 1.48, None),
        (9.61, 1.71, 2.0018),
        (22.042, d4, None),
        (INF, 0.0, None),  # 5
        (5.145, 2.06, 1.85135),
        (14.031, 0.87, 2.00069),
        (3.875, 2.23, 1.62263),
        (-105.851, 0.5, None),
        (INF, d10, None),  # 10
        (-120.0, 0.6, 1.883),
        (20.665, 2.0, 1.7859),
        (-13.109, d13, None),
        (-9.8, 0.9, 1.5254),
        (-28.539, 0.1, None),  # 15
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8159755B2/example-3")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
