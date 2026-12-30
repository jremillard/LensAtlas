"""Zoom projection lens, 13 elements, 21.12 to 31.33 mm, f/2.05 to 2.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14, d23, d27
    1: (28.39, 2.0, 0.6, 9.083785),
    2: (1.95, 5.87, 20.11, 9.086703),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (2.866, 6.953e-06, -6.237e-09, -1.736e-11, 5.577e-14, -4.693e-17),
    4: (0.0, 2.596e-06, -8.452e-09, -5.571e-11, 1.564e-13, -1.675e-16),
    22: (0.0, -2.575e-05, -1.74e-08, -1.603e-10, 4.215e-13, -8.473e-17),
    23: (33.4, -1.47e-05, -8.537e-09, -1.054e-10, 3.817e-13, -1.843e-16),
}  # fmt: skip


def rows(d8, d14, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (88.34, 2.55, 1.65844),  # 1
        (27.01, 6.9, None),
        (60.54, 4.0, 1.52996),
        (28.71, 14.21, None),
        (-44.6, 1.9, 1.48749),  # 5
        (63.06, 4.91, None),
        (99.19, 6.48, 1.834),
        (-94.95, d8, None),
        (69.85, 7.39, 1.834),
        (-60.11, 1.55, 1.84666),  # 10
        (-357.19, 22.62, None),
        (50.17, 3.96, 1.48749),
        (-114.02, 2.0, None),
        (INF, d14, None),
        (-342.59, 2.81, 1.49699),  # 15
        (-27.39, 1.0, 1.60342),
        (75.95, 19.63, None),
        (-27.26, 1.25, 1.76182),
        (1405.73, 0.15, None),
        (59.41, 10.11, 1.49699),  # 20
        (-26.61, 0.6, None),
        (1961.59, 4.0, 1.52996),
        (-133.3, d23, None),
        (99.77, 4.6, 1.80518),
        (-135.46, 2.0, None),  # 25
        (INF, 29.6, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7289281B1/embodiment-7")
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
