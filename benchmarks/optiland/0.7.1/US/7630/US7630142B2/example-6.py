"""Zoom lens, 13 elements, 4.75 to 46.38 mm, f/3.46 to 4.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d10, d14, d19, d22, d24
    1: (0.51, 13.48, 9.18, 1.39, 4.63, 6.17),
    2: (9.56, 4.67, 1.25, 5.16, 6.67, 8.29),
    3: (16.39, 0.98, 0.95, 9.55, 9.63, 1.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 5.07069e-07, -1.07496e-07, -2.8476e-10, 1.57752e-12),
    5: (0.0, 2.50503e-05, -2.66972e-07, 1.18662e-09, -1.69886e-12),
    7: (0.0, -0.000489796, -5.38468e-06, -2.51002e-09, -1.67791e-08),
    15: (0.0, 3.2892e-05, 1.1387e-06, -1.30908e-08, 1.67483e-10),
    19: (0.0, 0.000174075, 2.01408e-06, -3.08884e-08, 4.92822e-10),
    23: (0.0, -0.000408561, 1.38541e-06, -1.4086e-07, -3.27813e-10),
    24: (0.0, -0.000249782, 8.61175e-07, -1.05973e-07, -2.81721e-11),
}  # fmt: skip


def rows(d5, d10, d14, d19, d22, d24):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (653.204, 1.26, 1.84666),  # 1
        (43.561, 3.37, 1.48749),
        (-210.296, 0.15, None),
        (18.151, 4.62, 1.62299),
        (-145.174, d5, None),  # 5
        (-92.644, 0.9, 1.8061),
        (5.852, 2.86, None),
        (-24.154, 0.6, 1.883),
        (16.994, 1.95, 1.92286),
        (-712.41, d10, None),  # 10
        (INF, 1.0, None),
        (-601.72, 1.19, 1.80518),
        (-33.661, 10.3, None),
        (INF, d14, None),
        (13.76, 7.78, 1.61881),  # 15
        (-12.95, 0.7, 1.90366),
        (86.12, 0.15, None),
        (16.484, 2.85, 1.58423),
        (-28.611, d19, None),
        (19.36, 2.96, 1.48749),  # 20
        (-21.122, 0.73, 2.00069),
        (18.596, d22, None),
        (27.717, 2.87, 1.52542),
        (-14.958, d24, None),
        (INF, 0.85, 1.54771),  # 25
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.6, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7630142B2/example-6")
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
