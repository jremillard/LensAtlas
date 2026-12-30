"""Zoom viewfinder, angular magnification 0.47 to 1.17. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4
    1: (12.30517, 1.07581),
    2: (6.39377, 4.81279),
    3: (2.6549, 10.72175),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-8.4242, 3.0602e-05, 8.033e-06, -6.1918e-07, 1.7469e-08, 0.0, 0.0, 0.0),
    3: (-3.3034, 4.6366e-05, -2.2893e-06, -5.3163e-07, -3.6147e-09, -2.8136e-10, 8.4243e-11, -7.0649e-13),
    4: (-0.762, 0.00011224, -6.3043e-06, -1.6303e-07, -4.6213e-09, 0.0, 0.0, 0.0),
    7: (-3.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-4.3287, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-15.1834, 1.0, 1.58518),  # 1
        (14.6781, d2, None),
        (9.318, 3.0, 1.49108),
        (-9.6218, d4, None),
        (440.1634, 1.0, 1.58518),  # 5
        (13.3755, 15.8, None),
        (13.7046, 3.0, 1.49108),
        (-21.7772, 7.2869, None),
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
    lens = Optic("US5889620A/embodiment-1")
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
out["gamma_1"] = angular_magnification(lens)
out["dioptre"] = 1000 / focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
