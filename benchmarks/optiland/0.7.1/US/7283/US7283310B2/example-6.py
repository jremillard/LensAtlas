"""Zoom lens, 10 elements, 8.048 to 38.757 mm, f/2.88 to 4.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.4  # no value depends on it

POSITIONS = {  # d3, d9, d16, d18
    1: (0.8, 18.15, 8.62, 3.58),
    2: (10.1, 6.59, 9.6, 6.73),
    3: (18.34, 1.71, 19.76, 4.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (1.826, -0.000143848, 3.29825e-07, 1.52442e-07, 0.0),
    12: (0.0, 3.01488e-05, 8.1503e-07, 2.16546e-07, 0.0),
    18: (0.0, 3.59845e-05, -1.74722e-05, 7.23073e-07, -1.56839e-08),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (26.272, 1.0, 1.84666),  # 1
        (18.575, 3.4, 1.741),
        (130.489, d3, None),
        (57.666, 0.9, 1.883),
        (8.282, 2.4, None),  # 5
        (INF, 0.85, 1.883),
        (15.434, 0.99, None),
        (13.647, 2.3, 1.92286),
        (60.518, d9, None),
        (INF, 1.0, None),  # 10
        (14.164, 2.0, 1.7433),
        (-33.166, 0.2, None),
        (5.685, 2.2, 1.58913),
        (16.732, 0.01, 1.56384),
        (16.732, 0.8, 1.84666),  # 15
        (4.631, d16, None),
        (15.194, 2.0, 1.7433),
        (149.038, d18, None),
        (INF, 0.95, 1.54771),
        (INF, 0.6, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 1.0, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7283310B2/example-6")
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
