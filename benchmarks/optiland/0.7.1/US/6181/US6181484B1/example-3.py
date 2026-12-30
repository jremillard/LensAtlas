"""Zoom lens, 7 elements, 22.6 to 58 mm, f/6.2 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (6.33, 5.073306),
    2: (0.35, 36.17764),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.91578, -1.91757e-05, 1.28614e-07, -1.10816e-08, 8.72131e-11),
    4: (-0.0289, 0.0, -2.18283e-07, -9.98124e-09, -2.90363e-10),
    5: (-0.0671, 0.000327183, 4.54893e-06, -7.21002e-08, -1.24349e-09),
    6: (-0.31232, 0.000384013, 8.23351e-06, -7.32471e-08, 8.61178e-10),
    8: (1.79275, -3.75961e-05, -2.16012e-06, -3.7021e-08, -1.92628e-10),
    9: (2.05453, 0.000495951, 2.29732e-07, 5.7217e-09, -6.59658e-10),
    10: (6.33984, 0.00037142, 1.80256e-06, -5.37309e-08, 5.85641e-10),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-11.919, 1.57, 1.84665),  # 1
        (-17.788, 0.1, None),
        (16.735, 2.34, 1.58913),
        (38.632, 2.43, None),
        (141.545, 1.5, 1.58913),  # 5
        (-39.443, 0.65, None),
        (28.486, 2.58, 1.48749),
        (-18.651, d8, None),
        (-18.932, 1.6, 1.49023),
        (-19.003, 0.1, None),  # 10
        (-88.547, 1.2, 1.84665),
        (-51.749, 3.31, None),
        (-7.316, 0.95, 1.80236),
        (-27.186, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6181484B1/example-3")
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
print(json.dumps(out))
