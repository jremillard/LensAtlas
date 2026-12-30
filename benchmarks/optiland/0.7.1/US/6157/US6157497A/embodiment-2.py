"""Exposure system for 1:1 copies, Dyson type, NA 0.1, embodiment 2. Optiland 0.7.1.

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
    (230.38, 0.58, 1.50332),  # 1
    (-3.66, 0.11, None),
    (-2.93, 0.38, 1.60384),
    (-4.4, 0.05, None),
    (12.74, 0.55, 1.50332),  # 5
    (-5.27, 0.05, None),
    (-8.29, 0.38, 1.60384),
    (-41.15, 4.25, None),
    (11.17, 0.33, 1.5267),
    (8.23, 1.53, None),  # 10
    (-10.78, -1.53, "mirror"),
    (8.23, -0.33, 1.5267),
    (11.17, -4.25, None),
    (-41.15, -0.38, 1.60384),
    (-8.29, -0.05, None),  # 15
    (-5.27, -0.55, 1.50332),
    (12.74, -0.05, None),
    (-4.4, -0.38, 1.60384),
    (-2.93, -0.11, None),
    (-3.66, -0.58, 1.50332),  # 20
    (230.38, -2.33508, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6157497A/embodiment-2")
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
