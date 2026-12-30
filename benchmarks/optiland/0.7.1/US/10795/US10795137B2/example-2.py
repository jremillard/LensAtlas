"""Projection lens for a pocket projector, 7.91 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-45.7, -0.000225, 6.28e-06, -9.02e-08, 4.14e-10, 1.59e-12),
    2: (-0.804, -0.00121, 3.63e-05, -7.75e-07, 3.47e-09, 5.68e-11),
    10: (0.0, -3.46e-05, -4.64e-06, 8.82e-08, 7.61e-11, -4.24e-11),
    11: (0.0, 0.000286, -6.3e-06, 1.17e-07, -7.37e-10, -3.18e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.06, 1.5, 1.525),  # 1
    (3.78, 6.15, None),
    (11.52, 3.23, 1.806),
    (-33.37, 2.73, None),
    (INF, 2.86, None),  # 5
    (-10.37, 0.8, 1.548),
    (11.44, 4.39, 1.618),
    (-5.12, 0.8, 1.847),
    (-9.49, 3.44, None),
    (10.86, 3.05, 1.525),  # 10
    (-35.73, 8.323, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10795137B2/example-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["TT"] = None  # this program cannot calculate it
print(json.dumps(out))
