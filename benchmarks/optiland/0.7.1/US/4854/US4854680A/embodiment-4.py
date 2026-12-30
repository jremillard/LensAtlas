"""Zoom viewfinder, angular magnification 0.45 to 0.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9
    1: (23.108, 0.5, 0.8),
    2: (14.095, 3.309, 7.344),
    3: (8.313, 0.5, 16.015),
}


def rows(d4, d7, d9):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (494.598, 1.0, 1.804),  # 1
        (38.387, 3.752, None),
        (-53.422, 1.0, 1.55963),
        (33.062, d4, None),
        (100.077, 2.397, 1.80518),  # 5
        (30.804, 7.088, 1.72916),
        (-49.534, d7, None),
        (36.01, 4.301, 1.883),
        (-196.828, d9, None),
        (-95.438, 1.0, 1.58913),  # 10
        (23.21, 10.9, None),
        (INF, 0.8, 1.50137),
        (INF, 14.1, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4854680A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
