"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.34 to 5.04. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d16, d18
    1: (0.41, 12.0, 2.67, 2.71),
    2: (5.31, 4.59, 7.62, 3.01),
    3: (13.44, 0.99, 8.82, 2.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.92762e-05, 2.7776e-08, -9.15888e-10, 5.47248e-12),
    5: (0.0, 0.000512256, -8.09209e-06, 5.44024e-08, -6.67324e-12),
    6: (0.0, 0.000191988, 2.22338e-05, -1.14828e-06, 1.57738e-08),
    12: (0.0, -0.000554571, 8.24357e-06, 6.09385e-06, 2.87293e-08),
    13: (0.0, 0.00150568, 4.5647e-05, 1.7779e-05, -7.2883e-07),
    17: (0.0, 1.37155e-05, 2.72491e-05, -1.36332e-06, 2.65001e-08),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (83.788, 0.8, 2.0017),  # 1
        (34.719, 0.1, None),
        (22.922, 3.35, 1.76802),
        (-51.39, d4, None),
        (-20.901, 0.79, 1.816),  # 5
        (10.215, 2.15, None),
        (63.089, 0.63, 1.883),
        (8.978, 0.91, None),
        (11.325, 2.43, 1.92286),
        (82.634, d10, None),  # 10
        (INF, 0.1, None),
        (4.654, 2.7, 1.58913),
        (-15.636, 0.1, None),
        (5.506, 1.38, 1.58913),
        (18.812, 0.8, 2.00069),  # 15
        (3.248, d16, None),
        (17.62, 2.07, 1.7433),
        (-29.17, d18, None),
        (INF, 0.4, 1.54771),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7477455B2/example-7")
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
