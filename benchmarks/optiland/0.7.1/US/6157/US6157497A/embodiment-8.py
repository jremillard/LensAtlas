"""Exposure system for 1:1 copies, Dyson type, NA 0.1, embodiment 8. Optiland 0.7.1.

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
DISTANCE = 2.43  # of the object

ROWS = [  # radius, thickness, index
    (-8.43, 0.39, 1.48088),  # 1
    (-4.68, 0.04, None),
    (-27.09, 0.54, 1.48088),
    (-2.63, 0.35, 1.60384),
    (-7.41, 0.04, None),  # 5
    (5.15, 0.43, 1.48088),
    (-33.16, 4.63, None),
    (9.38, 0.33, 1.48088),
    (5.77, 0.65, None),
    (-9.88, -0.65, "mirror"),  # 10
    (5.77, -0.33, 1.48088),
    (9.38, -4.63, None),
    (-33.16, -0.43, 1.48088),
    (5.15, -0.04, None),
    (-7.41, -0.35, 1.60384),  # 15
    (-2.63, -0.54, 1.48088),
    (-27.09, -0.04, None),
    (-4.68, -0.39, 1.48088),
    (-8.43, -2.459194, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6157497A/embodiment-8")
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
