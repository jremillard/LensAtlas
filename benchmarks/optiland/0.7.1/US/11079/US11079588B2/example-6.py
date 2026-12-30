"""Relay lens of a rigid endoscope, 8 lenses, NA 0.1. Optiland 0.7.1.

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
DISTANCE = 5.0  # of the object

ROWS = [  # radius, thickness, index
    (20.297, 33.84, 1.69895),  # 1
    (-54.889, 0.65, None),
    (21.275, 3.82, 1.497),
    (-11.733, 0.8, 1.63387),
    (-10.985, 2.7, 1.883),  # 5
    (-25.624, 2.05, None),
    (INF, 2.05, None),
    (25.624, 2.7, 1.883),
    (10.985, 0.8, 1.63387),
    (11.733, 3.82, 1.497),  # 10
    (-21.275, 0.65, None),
    (54.889, 33.84, 1.69895),
    (-20.297, 5.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11079588B2/example-6")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
