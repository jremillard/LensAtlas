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
    1: (25.71, 11.53),
    2: (15.36, 17.93),
    3: (9.76, 27.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 0.001076, -1.784e-05, 4.593e-07, 0.0),
    5: (0.0, -0.0009575, -9.161e-07, 5.34e-07, -2.065e-08),
    13: (0.0, -0.0001015, 6.566e-06, -5.21e-07, 1.143e-08),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (11.82, 6.0, 1.49171),  # 1
        (-6.82, 13.0, None),
        (11.04, 4.0, 1.49171),
        (99.6, d4, None),
        (11.6, 3.5, 1.49171),  # 5
        (-7.03, 1.94, None),
        (-44.84, 1.6, 1.80518),
        (7.89, 2.64, None),
        (16.02, 3.5, 1.49171),
        (-10.39, d10, None),  # 10
        (30.0, 3.0, 1.49171),
        (INF, 20.0, None),
        (17.0, 3.5, 1.49171),
        (-21.51, 16.0, None),
        (INF, 0.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5055868A/example-3")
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
