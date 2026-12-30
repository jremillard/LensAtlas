"""Zoom viewfinder, angular magnification 0.45 to 0.79. Optiland 0.7.1.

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

POSITIONS = {  # d4, d6, d8
    1: (21.349, 0.71, 0.899),
    2: (15.778, 2.709, 4.472),
    3: (11.251, 1.916, 9.792),
}


def rows(d4, d6, d8):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (942.099, 1.0, 1.58144),  # 1
        (17.407, 1.938, None),
        (-153.024, 1.0, 1.58144),
        (24.249, d4, None),
        (54.974, 3.707, 1.72916),  # 5
        (-30.7, d6, None),
        (24.84, 2.752, 1.72916),
        (131.787, d8, None),
        (-52.27, 1.0, 1.59551),
        (20.389, 10.0, None),  # 10
        (INF, 0.8, 1.50137),
        (INF, 15.0, None),
        (INF, 0.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4854680A/embodiment-3")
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
