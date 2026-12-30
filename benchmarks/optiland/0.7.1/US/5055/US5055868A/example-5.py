"""Viewfinder, 9 elements, angular magnification 0.2 to 1.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (51.29, 12.88, 23.5),
    2: (27.7, 23.54, 23.5),
    3: (16.18, 53.88, 23.5),
}


def rows(d6, d14, d16):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-20.02, 4.0, 1.6968),  # 1
        (-10.16, 0.3, None),
        (21.02, 4.0, 1.48749),
        (-17.92, 12.21, None),
        (12.93, 4.0, 1.50137),  # 5
        (98.42, d6, None),
        (20.64, 3.0, 1.51633),
        (-26.74, 0.2, None),
        (9.64, 3.0, 1.51633),
        (-267.23, 2.28, None),  # 10
        (-14.49, 2.0, 1.80518),
        (9.64, 2.48, None),
        (67.21, 3.0, 1.71299),
        (-11.21, d14, None),
        (18.0, 3.0, 1.50137),  # 15
        (INF, d16, None),
        (34.96, 3.0, 1.71299),
        (-35.06, 16.0, None),
        (INF, 0.0, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5055868A/example-5")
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
