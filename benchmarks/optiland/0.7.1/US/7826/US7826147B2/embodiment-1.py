"""Zoom projection lens, 15 elements, 30.3 to 54.7 mm, f/2 to 2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it
DISTANCE = 3000.0  # of the object

POSITIONS = {  # d10, d12, d14, d18, d26, d32
    1: (57.339, 0.5, 4.755, 28.95, 1.323, 13.385),
    2: (12.704, 18.429, 29.625, 17.627, 14.482, 13.385),
    3: (0.753, 0.89, 43.494, 14.588, 33.142, 13.385),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 6.21678e-06, -5.59737e-09, 6.6858e-11, -1.72601e-13, 2.49518e-16),
    6: (0.0, -3.42988e-06, -1.05626e-08, 5.2907e-11, -1.56271e-13, 1.96587e-16),
}  # fmt: skip


def rows(d10, d12, d14, d18, d26, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (37.06989, 5.0, 1.84666),  # 1
        (24.48506, 9.631, None),
        (34.89594, 5.0, 1.84666),
        (28.94599, 5.992, None),
        (152.84434, 3.2, 1.52996),  # 5
        (40.31055, 10.852, None),
        (-26.46739, 5.0, 1.51633),
        (-45.69863, 0.479, None),
        (-636.65633, 6.49, 1.834),
        (-57.00065, d10, None),  # 10
        (127.68378, 3.639, 1.48749),
        (453.24993, d12, None),
        (88.12788, 5.618, 1.7432),
        (-1237.15164, d14, None),
        (-126.98282, 2.0, 1.72047),  # 15
        (35.16, 6.339, 1.84666),
        (722.84072, 2.728, None),
        (INF, d18, None),
        (-1295.15805, 2.0, 1.76182),
        (32.41414, 9.192, 1.48749),  # 20
        (-37.51828, 1.722, None),
        (-30.48106, 2.0, 1.7495),
        (69.30141, 6.269, 1.48749),
        (-76.76585, 0.1, None),
        (127.59388, 8.856, 1.497),  # 25
        (-39.26627, d26, None),
        (85.90838, 5.027, 1.84666),
        (-12212.30429, 2.5, None),
        (INF, 43.0, 1.5168),
        (INF, 5.0, None),  # 30
        (INF, 23.0, 1.80518),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7826147B2/embodiment-1")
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
lens = build(table, distance=DISTANCE)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["bf_3"] = focus(lens)
print(json.dumps(out))
