"""Exposure system for 1:1 copies, Dyson type, NA 0.1, embodiment 7. Optiland 0.7.1.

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
DISTANCE = 2.29  # of the object

ROWS = [  # radius, thickness, index
    (-7.12, 0.39, 1.48088),  # 1
    (-4.33, 0.04, None),
    (-34.6, 0.54, 1.48088),
    (-2.62, 0.35, 1.60384),
    (-7.75, 0.04, None),  # 5
    (5.78, 0.43, 1.48088),
    (-24.55, 4.43, None),
    (9.6, 0.33, 1.48088),
    (6.24, 1.1, None),
    (-10.01, -1.1, "mirror"),  # 10
    (6.24, -0.33, 1.48088),
    (9.6, -4.43, None),
    (-24.55, -0.43, 1.48088),
    (5.78, -0.04, None),
    (-7.75, -0.35, 1.60384),  # 15
    (-2.62, -0.54, 1.48088),
    (-34.6, -0.04, None),
    (-4.33, -0.39, 1.48088),
    (-7.12, -2.262645, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6157497A/embodiment-7")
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
