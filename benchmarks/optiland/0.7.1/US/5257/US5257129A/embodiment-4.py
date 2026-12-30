"""Zoom viewfinder, angular magnification 0.36 to 1.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (9.167, 8.119, 5.266),
    2: (3.345, 7.847, 11.36),
    3: (1.5, 1.5, 19.552),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0020346, 1.9328e-05, -8.9468e-07),
    3: (0.0, -0.0025383, 4.8005e-05, -5.6948e-06),
    5: (0.0, -0.00022834, -4.3132e-05, 3.646e-06),
    7: (0.0, -0.00049891, -2.1135e-06, 7.6789e-07),
    11: (0.0, -0.00026893, -2.3144e-06, -1.2955e-07),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-66.1109, 1.0, 1.58362),  # 1
        (5.7868, d2, None),
        (4.5614, 1.9553, 1.4923),
        (9.4144, d4, None),
        (10.811, 2.0, 1.4923),  # 5
        (-17.2905, d6, None),
        (-68.9557, 10.6673, 1.4923),
        (-27.4038, 2.0, None),
        (13.6488, 32.0, 1.4923),
        (INF, 1.159, None),  # 10
        (7.018, 4.2547, 1.4923),
        (14.888, 15.0, None),
        (INF, 0.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5257129A/embodiment-4")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
