"""Zoom lens, 8 elements, 6.53 to 31.35 mm, f/3.48 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d7, d13, d15
    1: (0.83, 7.76, 3.33, 3.57),
    2: (4.62, 4.82, 8.67, 3.05),
    3: (9.44, 1.68, 9.94, 2.74),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 4.12725e-05, 6.93194e-08, -5.03992e-09, 4.54452e-11, 0.0, 0.0, 0.0),
    4: (0.232, 0.000306592, 2.98441e-05, -1.5286e-06, 2.61101e-08, 0.0, 0.0, 0.0),
    5: (-0.394, -0.00038232, 7.70476e-05, -2.22263e-06, 6.93214e-08, 0.0, 0.0, 0.0),
    9: (-0.234, -0.000941013, 4.11176e-05, 4.33798e-06, 1.94113e-06, 0.0, 0.0, 0.0),
    10: (0.0, 0.00153267, 3.70795e-05, 2.25354e-06, 4.16624e-06, 0.0, 0.0, 0.0),
    14: (-187.333, 0.00110703, -7.60484e-05, 4.34536e-06, -8.93179e-08, 1.7531e-11, -1.6458e-10, 7.61748e-12),
}  # fmt: skip


def rows(d3, d7, d13, d15):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (13.941, 0.8, 1.92286),  # 1
        (10.26, 3.33, 1.58233),
        (-45.37, d3, None),
        (-13.175, 0.9, 1.83481),
        (4.18, 0.8, None),  # 5
        (5.674, 2.07, 1.94595),
        (9.459, d7, None),
        (INF, 0.0, None),
        (4.39, 1.6, 1.51573),
        (-10.248, 0.1, None),  # 10
        (7.016, 2.0, 1.7725),
        (-4.424, 0.4, 1.7495),
        (3.071, d13, None),
        (27.505, 1.87, 1.7433),
        (-21.289, d15, None),  # 15
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.36, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7990438B2/example-1")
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
