"""Zoom viewfinder, angular magnification 0.39 to 0.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (22.037, 0.596),
    2: (12.535, 10.098),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.43833, -2.3946e-06, -3.5215e-06, 2.4875e-07, -5.5338e-09),
    4: (-0.549576, 5.9016e-05, -1.3415e-06, 2.5966e-08, -1.5907e-10),
    5: (-8.445749, -0.0001322, 4.2543e-06, -4.9102e-07, 1.563e-08),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 7: radius, thickness, index."""
    return [
        (36.277, 1.2, 1.49023),  # 1
        (5.773, d2, None),
        (20.928, 6.5, 1.49023),
        (-12.226, d4, None),
        (-19.644, 1.0, 1.49023),  # 5
        (37.641, 15.0, None),
        (INF, 0.0, None),  # 7
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6310732B1/example-3")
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
print(json.dumps(out))
