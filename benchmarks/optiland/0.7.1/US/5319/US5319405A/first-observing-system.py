"""Zoom viewfinder, angular magnification 0.35 to 0.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14
    1: (14.42, 40.48),
    2: (9.04, 44.29),
    3: (5.23, 49.67),
}


def rows(d6, d14):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (37.0, 5.0, 1.7725),  # 1
        (-25.73, 0.5, None),
        (30.0, 4.0, 1.6968),
        (-70.0, 11.0, None),
        (22.0, 4.0, 1.6968),  # 5
        (-25.0, d6, None),
        (13.0, 2.8, 1.6968),
        (-20.0, 3.0, None),
        (-15.0, 1.2, 1.80518),
        (20.0, 3.0, None),  # 10
        (27.0, 2.8, 1.6968),
        (-12.6, 2.0, None),
        (26.0, 3.0, 1.51633),
        (-26.0, d14, None),
        (50.0, 3.0, 1.51633),  # 15
        (-21.98, 16.0, None),
        (INF, 0.0, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5319405A/first-observing-system")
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
