"""Zoom viewfinder, angular magnification 0.45 to 1.15. Optiland 0.7.1.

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

POSITIONS = {  # d2, d6
    1: (13.228, 1.0),
    2: (5.976, 5.101),
    3: (1.72, 11.252),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00033284, 2.1273e-05, -1.675e-06),
    6: (0.0, 0.00025866, -1.9639e-06, 6.3589e-08),
    12: (0.0, 0.00011251, 3.1703e-07, 6.2827e-09),
}  # fmt: skip


def rows(d2, d6):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-14.914, 1.0, 1.58362),  # 1
        (16.651, d2, None),
        (-9.054, 2.811, 1.4923),
        (-7.694, 0.1, None),
        (10.889, 2.335, 1.4923),  # 5
        (-20.789, d6, None),
        (-49.154, 30.0, 1.4923),
        (INF, 1.0, None),
        (14.378, 2.0, 1.4923),
        (INF, 18.0904, None),  # 10
        (64.631, 2.147, 1.4923),
        (-12.809, 15.0, None),
        (INF, 0.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5231534A/embodiment-3")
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
