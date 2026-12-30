"""Viewfinder, 11 elements, angular magnification 0.423 to 1.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (29.936, 18.038),
    2: (18.186, 52.037),
}


def rows(d6, d16):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-94.23, 5.81, 1.51633),  # 1
        (-9.648, 1.86, None),
        (14.432, 3.51, 1.51633),
        (29.228, 6.85, None),
        (12.737, 3.98, 1.7725),  # 5
        (21.439, d6, None),
        (15.692, 2.5, 1.60311),
        (-18.888, 0.2, None),
        (8.254, 3.0, 1.60311),
        (12.454, 2.95, None),  # 10
        (-11.28, 2.0, 1.84666),
        (8.309, 1.4, None),
        (-16.69, 3.0, 1.713),
        (-10.741, 0.2, None),
        (18.715, 4.0, 1.48749),  # 15
        (-13.247, d16, None),
        (-107.395, 2.65, 1.50137),
        (-18.0, 27.1, None),
        (200.0, 2.5, 1.48171),
        (-34.0, 0.3, None),  # 20
        (34.0, 2.5, 1.49171),
        (-200.0, 17.0, None),
        (INF, 0.0, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5055868A/example-1")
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
print(json.dumps(out))
