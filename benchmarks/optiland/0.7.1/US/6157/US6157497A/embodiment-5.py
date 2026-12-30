"""Exposure system for 1:1 copies, Dyson type, NA 0.1, embodiment 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.436  # um
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 2.05  # of the object

ROWS = [  # radius, thickness, index
    (-65.99, 0.41, 1.60384),  # 1
    (25.92, 0.05, None),
    (12.47, 0.55, 1.50332),
    (-4.06, 0.11, None),
    (-3.24, 0.41, 1.5267),  # 5
    (-5.31, 0.05, None),
    (27.75, 0.55, 1.50332),
    (-4.33, 0.08, None),
    (-4.41, 0.41, 1.5267),
    (-7.07, 3.91, None),  # 10
    (15.06, 0.41, 1.5267),
    (9.05, 1.6, None),
    (-10.79, -1.6, "mirror"),
    (9.05, -0.41, 1.5267),
    (15.06, -3.91, None),  # 15
    (-7.07, -0.41, 1.5267),
    (-4.41, -0.08, None),
    (-4.33, -0.55, 1.50332),
    (27.75, -0.05, None),
    (-5.31, -0.41, 1.5267),  # 20
    (-3.24, -0.11, None),
    (-4.06, -0.55, 1.50332),
    (12.47, -0.05, None),
    (25.92, -0.41, 1.60384),
    (-65.99, -2.078944, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6157497A/embodiment-5")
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
