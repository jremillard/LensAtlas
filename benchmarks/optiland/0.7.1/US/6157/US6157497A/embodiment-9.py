"""Exposure system for 1:1 copies, Dyson type, NA 0.1, embodiment 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.436  # um
STOP = 10
EPD = 1.0  # no value depends on it
DISTANCE = 2.23  # of the object

ROWS = [  # radius, thickness, index
    (-359.7, 0.54, 1.48088),  # 1
    (-2.41, 0.33, 1.60384),
    (-4.79, 0.04, None),
    (7.53, 0.61, 1.48088),
    (-18.03, 1.38, None),  # 5
    (5.71, 0.85, 1.48088),
    (18.35, 0.11, None),
    (7.39, 0.84, 1.60384),
    (3.9, 2.23, None),
    (-9.01, -2.23, "mirror"),  # 10
    (3.9, -0.84, 1.60384),
    (7.39, -0.11, None),
    (18.35, -0.85, 1.48088),
    (5.71, -1.38, None),
    (-18.03, -0.61, 1.48088),  # 15
    (7.53, -0.04, None),
    (-4.79, -0.33, 1.60384),
    (-2.41, -0.54, 1.48088),
    (-359.7, -2.233517, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6157497A/embodiment-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
