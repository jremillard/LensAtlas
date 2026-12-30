"""Projection zoom lens, 14 elements, 12.8 to 16.5 mm, f/2.56 to 3.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 0.64  # no value depends on it

POSITIONS = {  # d9, d16, d18, d23, d30, d32
    1: (4.72, 6.28, 6.7, 0.89, 33.6, 0.08569617),
    2: (5.04, 3.44, 5.91, 1.3, 36.51, 0.03525841),
    3: (5.24, 1.09, 3.75, 1.76, 40.35, -0.01069057),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 7.71463e-05, -1.79058e-07, 2.66269e-10, 2.73554e-14, -4.96654e-16, 4.47504e-19, -7.19761e-23),
    4: (0.0, 6.27771e-05, -9.06057e-08, -1.20256e-10, 6.07468e-13, 9.42548e-16, -5.03098e-18, 4.67687e-21),
    29: (0.0, 9.12044e-07, 5.93077e-08, 1.81951e-09, -1.54158e-12, 0.0, 0.0, 0.0),
    30: (0.0, 1.71924e-05, 4.8552e-08, 9.3188e-10, 4.09439e-12, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d16, d18, d23, d30, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (87.313, 2.3, 1.804),  # 1
        (34.946, 9.0, None),
        (-30.796, 4.97, 1.53111),
        (-45.73, 7.72, None),
        (INF, 0.0, None),  # 5
        (INF, 46.0, 1.5168),
        (INF, 0.3, None),
        (446.731, 2.0, 1.84666),
        (42.123, d9, None),
        (-482.956, 6.36, 1.8061),  # 10
        (-29.627, 2.84, None),
        (-35.487, 1.5, 1.43875),
        (20.948, 3.94, None),
        (143.037, 7.27, 1.64769),
        (-16.169, 1.8, 1.7725),  # 15
        (612.359, d16, None),
        (36.151, 6.0, 1.72),
        (97.309, d18, None),
        (29.484, 3.73, 1.697),
        (87.998, 4.78, None),  # 20
        (17.278, 5.29, 1.497),
        (-298.945, 0.3, None),
        (INF, d23, None),
        (112.122, 1.5, 1.834),
        (9.988, 5.54, 1.48749),  # 25
        (-113.311, 3.05, None),
        (-13.173, 1.6, 1.8),
        (-21.874, 0.3, None),
        (-292.846, 4.37, 1.48749),
        (-16.774, d30, None),  # 30
        (INF, 1.0, 1.5168),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9746652B2/example-8")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
