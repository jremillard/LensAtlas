"""Zoom viewfinder, angular magnification 0.36 to 0.89. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d6
    1: (18.32615, 1.00086, 11.07766),
    2: (11.90344, 1.03713, 17.46409),
    3: (6.44245, 3.67788, 20.28434),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.3624, -3.0035e-06, 1.1601e-05, -7.3901e-07, 1.4585e-08, 0.0, 0.0, 0.0),
    3: (-1.9362, 3.0146e-05, -1.8191e-05, -1.3902e-07, 4.8482e-08, -6.5461e-09, -8.7973e-10, 8.8788e-11),
    4: (-0.6348, -0.00010603, -2.3947e-05, 1.4123e-07, -1.0914e-07, 0.0, 0.0, 0.0),
    6: (1.008, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-3.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-4.3287, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (40.9199, 1.0, 1.58518),  # 1
        (6.7935, d2, None),
        (8.4089, 2.9, 1.49108),
        (-11.4801, d4, None),
        (15.1064, 1.0, 1.58518),  # 5
        (7.5339, d6, None),
        (13.8519, 3.0, 1.49108),
        (-23.8545, 4.8232, None),
        (INF, 1.0, 1.52216),
        (INF, 8.39, None),  # 10
        (INF, 15.24, 1.5711),
        (INF, 1.0, None),
        (20.3196, 3.0, 1.49108),
        (-20.3618, 15.0, None),
        (INF, 0.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5956178A/embodiment-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["dioptre"] = 1000 / focus(lens)
out["gamma_1"] = angular_magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
