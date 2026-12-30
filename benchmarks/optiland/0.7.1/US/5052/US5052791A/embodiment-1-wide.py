"""Viewfinder, 8 elements, angular magnification 0.475. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (INF, 1.0, 1.5),  # 1
    (INF, 1.0, None),
    (26.6662, 1.0, 1.51633),
    (-29.7573, 0.001, 1.5),
    (29.7573, 1.0, 1.51633),  # 5
    (-26.6662, 12.77, None),
    (INF, 75.0, 1.51633),
    (INF, 12.77, None),
    (39.8927, 1.0, 1.51633),
    (-60.028, 0.01, 1.7),  # 10
    (60.028, 1.0, 1.51633),
    (-43.2329, 15.0, None),
    (INF, 0.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5052791A/embodiment-1-wide")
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
lens = build(ROWS)
out["gamma"] = angular_magnification(lens)
print(json.dumps(out))
