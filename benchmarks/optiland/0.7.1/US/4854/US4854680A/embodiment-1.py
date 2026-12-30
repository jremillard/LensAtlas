"""Zoom viewfinder, angular magnification 0.45 to 0.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (21.1, 0.49, 0.5),
    2: (17.44, 1.11, 3.54),
    3: (14.51, 0.54, 7.04),
}


def rows(d2, d4, d6):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-37.787, 1.0, 1.7725),  # 1
        (20.512, d2, None),
        (INF, 3.7, 1.50137),
        (-24.001, d4, None),
        (27.047, 3.97, 1.72916),  # 5
        (-119.184, d6, None),
        (-146.355, 1.0, 1.5927),
        (20.997, 10.44, None),
        (INF, 0.8, 1.50137),
        (INF, 15.0, None),  # 10
        (INF, 0.0, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4854680A/embodiment-1")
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
