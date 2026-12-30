"""Zoom viewfinder, angular magnification 0.31 to 1.08. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d8
    1: (2.4, 13.0, 0.8),
    2: (7.12, 3.96, 5.12),
    3: (4.02, 0.33, 11.85),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (8.13, 0.000339, -4.65e-06, 7.01e-09),
    8: (1.41, 0.000267, 6.19e-07, 2.05e-08),
    9: (-41.83, 0.000137, -7.6e-08, -9.92e-07),
    14: (-2.76, 3.2e-05, 3.24e-06, -3.28e-09),
}  # fmt: skip


def rows(d2, d4, d8):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (11.5, 1.0, 1.58752),  # 1
        (7.78, d2, None),
        (-61.51, 1.0, 1.58752),
        (11.23, d4, None),
        (16.75, 2.8, 1.49329),  # 5
        (-9.72, 0.5, None),
        (5.97, 1.9, 1.49329),
        (9.55, d8, None),
        (15.0, 11.13, 1.58752),
        (-15.0, 2.5, None),  # 10
        (INF, 14.86, 1.58752),
        (INF, 0.53, None),
        (13.24, 2.5, 1.49329),
        (-12.5, 13.0, None),
        (INF, 0.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5861986A/embodiment-1")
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
