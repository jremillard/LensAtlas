"""Viewfinder, 7 elements, angular magnification 0.37 to 1.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (37.23, 12.09),
    2: (24.0, 20.24),
    3: (16.86, 32.46),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 0.0005945, -6.726e-07, 2.489e-07, 0.0),
    5: (0.0, -0.000521, -1.197e-06, -6.206e-08, -3.372e-09),
    13: (0.0, -0.0001688, 1.031e-05, -5.251e-07, 9.732e-09),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (15.2, 6.0, 1.49171),  # 1
        (-6.82, 13.0, None),
        (12.32, 4.0, 1.49171),
        (99.6, d4, None),
        (7.21, 5.0, 1.49171),  # 5
        (-14.96, 2.47, None),
        (-102.15, 2.0, 1.80518),
        (6.29, 3.36, None),
        (17.49, 4.0, 1.49171),
        (-10.36, d10, None),  # 10
        (30.0, 3.0, 1.49171),
        (INF, 20.0, None),
        (15.0, 3.5, 1.49171),
        (-26.39, 16.0, None),
        (INF, 0.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5055868A/example-4")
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
    lens.fields.add(y=1)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def angular_magnification(lens):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    _, u = lens.paraxial.chief_ray()
    return abs(value(u[-2]) / value(u[0]))


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
