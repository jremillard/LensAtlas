"""Zoom viewfinder, angular magnification 0.46 to 0.81. Optiland 0.7.1.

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
    1: (6.87908, 1.13449, 12.67853),
    2: (4.22846, 2.4307, 14.03294),
    3: (2.08685, 5.64693, 12.95832),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-13.3843, 2.7732e-05, 1.7889e-05, -2.9991e-06, 1.8759e-07, 0.0, 0.0, 0.0),
    3: (-6.8798, 0.00023514, 0.00018689, -5.6446e-05, 7.2011e-06, -4.0422e-07, -1.9716e-09, 8.2776e-10),
    4: (2.81, 0.0009827, 0.00015457, -1.6221e-05, 1.105e-06, 0.0, 0.0, 0.0),
    7: (-3.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-4.3287, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-10.2693, 1.0, 1.58518),  # 1
        (17.7496, d2, None),
        (7.9334, 3.465, 1.49108),
        (-7.2651, d4, None),
        (17.6678, 1.0, 1.58518),  # 5
        (9.2991, d6, None),
        (10.4096, 3.0, 1.49108),
        (-21.486, 1.1359, None),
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
    lens = Optic("US5889620A/embodiment-4")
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
