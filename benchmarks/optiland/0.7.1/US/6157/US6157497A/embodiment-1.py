"""Exposure system for 1:1 copies, Dyson type, NA 0.1, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.436  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 2.33  # of the object

ROWS = [  # radius, thickness, index
    (-11.87, 0.38, 1.60384),  # 1
    (-5.42, 0.05, None),
    (-85.84, 0.55, 1.50332),
    (-3.0, 0.08, None),
    (-2.94, 0.33, 1.60384),  # 5
    (-18.79, 0.05, None),
    (6.8, 0.44, 1.50332),
    (-10.44, 3.77, None),
    (7.63, 0.33, 1.5267),
    (5.47, 1.35, None),  # 10
    (-9.94, -1.35, "mirror"),
    (5.47, -0.33, 1.5267),
    (7.63, -3.77, None),
    (-10.44, -0.44, 1.50332),
    (6.8, -0.05, None),  # 15
    (-18.79, -0.33, 1.60384),
    (-2.94, -0.08, None),
    (-3.0, -0.55, 1.50332),
    (-85.84, -0.05, None),
    (-5.42, -0.38, 1.60384),  # 20
    (-11.87, -2.337205, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6157497A/embodiment-1")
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
