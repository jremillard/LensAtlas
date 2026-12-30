"""Zoom lens, 14 elements, 6.4 to 62.59 mm, f/3.51 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d18, d25, d28
    1: (0.7, 13.38, 15.45, 4.71, 11.3),
    2: (8.32, 5.75, 7.06, 11.81, 12.53),
    3: (13.58, 0.5, 0.5, 27.9, 3.06),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -8.22508e-06, -1.37269e-08, 9.63885e-12, -2.31603e-13),
    10: (0.0, -0.00026655, -1.83735e-06, -6.13298e-09, -4.95749e-10),
    19: (0.003, -0.00010214, 1.6215e-06, -6.60157e-08, 1.35535e-09),
    20: (0.0, 9.05331e-05, 1.77154e-06, -7.96448e-08, 1.6453e-09),
    28: (0.0, 0.000193468, 1.24115e-06, -2.20183e-08, 2.20113e-10),
}  # fmt: skip


def rows(d8, d13, d18, d25, d28):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (-82.069, 1.25, 1.92286),  # 1
        (28.798, 1.67, None),
        (INF, 20.0, 2.0033),
        (INF, 0.2, None),
        (142.78, 2.99, 1.6968),  # 5
        (-38.246, 0.2, None),
        (20.625, 3.98, 1.6935),
        (-330.679, d8, None),
        (-84.749, 1.0, 1.8061),
        (8.103, 1.29, None),  # 10
        (21.123, 0.75, 1.883),
        (10.413, 2.06, 1.92286),
        (25.612, d13, None),
        (25.148, 1.73, 1.92286),
        (-277.094, 0.51, None),  # 15
        (INF, 2.39, None),
        (-17.097, 0.8, 1.834),
        (-350.515, d18, None),
        (12.3, 3.98, 1.497),
        (-19.049, 0.2, None),  # 20
        (30.391, 2.43, 1.497),
        (-29.542, 0.2, None),
        (53.684, 3.14, 1.6968),
        (-10.68, 0.7, 1.834),
        (15.94, d25, None),  # 25
        (-15.689, 0.65, 1.834),
        (19.707, 5.06, 1.58313),
        (-9.604, d28, None),
        (INF, 0.75, 1.51633),
        (INF, 0.5, None),  # 30
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7508593B2/example-7")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
