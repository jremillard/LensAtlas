"""Zoom viewfinder, angular magnification 0.31 to 1.23. Optiland 0.7.1.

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
    1: (1.6, 12.8, 0.3),
    2: (6.18, 3.31, 5.22),
    3: (1.56, 0.23, 12.92),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (8.0, 0.000173, -4.14e-06, 6.17e-09),
    4: (-4.83, -0.000254, -4.61e-07, -6.37e-08),
    8: (2.24, 0.000258, 5.86e-07, 2.02e-08),
    9: (-41.31, 0.000269, 2.55e-06, 7.54e-10),
    14: (-1.59, 6e-05, 6.09e-06, -1.82e-08),
}  # fmt: skip


def rows(d2, d4, d8):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (11.5, 1.0, 1.58752),  # 1
        (7.19, d2, None),
        (-34.01, 1.0, 1.58752),
        (15.34, d4, None),
        (12.04, 1.6, 1.49329),  # 5
        (-10.84, 0.3, None),
        (5.18, 1.5, 1.49329),
        (6.89, d8, None),
        (14.61, 11.38, 1.58752),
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
    lens = Optic("US5861986A/embodiment-2")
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
