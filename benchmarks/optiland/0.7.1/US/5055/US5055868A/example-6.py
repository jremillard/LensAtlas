"""Viewfinder, 8 elements, angular magnification 0.36 to 2.07. Optiland 0.7.1.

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
    1: (51.29, 28.77),
    2: (27.7, 39.43),
    3: (16.18, 69.77),
}


def rows(d6, d14):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-20.08, 4.0, 1.6968),  # 1
        (-10.16, 0.3, None),
        (21.02, 4.0, 1.48749),
        (-17.92, 12.2, None),
        (12.98, 4.0, 1.50137),  # 5
        (98.42, d6, None),
        (20.64, 3.0, 1.51633),
        (-26.74, 0.2, None),
        (9.64, 3.0, 1.51633),
        (-267.23, 2.28, None),  # 10
        (-14.49, 2.0, 1.80518),
        (9.64, 2.48, None),
        (67.21, 3.0, 1.71299),
        (-11.21, d14, None),
        (15.0, 3.0, 1.49171),  # 15
        (-13.55, 16.0, None),
        (INF, 0.0, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5055868A/example-6")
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
