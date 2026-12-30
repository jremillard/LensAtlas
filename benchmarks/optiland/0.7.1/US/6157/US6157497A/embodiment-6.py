"""Exposure system for 1:1 copies, Dyson type, NA 0.1, embodiment 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.436  # um
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 2.29  # of the object

ROWS = [  # radius, thickness, index
    (-12.83, 0.55, 1.50332),  # 1
    (-2.24, 0.38, 1.60384),
    (-5.05, 0.05, None),
    (10.57, 0.55, 1.50332),
    (-8.2, 0.38, 1.5267),  # 5
    (-12.32, 4.81, None),
    (8.99, 0.38, 1.5267),
    (7.56, 2.6, None),
    (-12.33, -2.6, "mirror"),
    (7.56, -0.38, 1.5267),  # 10
    (8.99, -4.81, None),
    (-12.32, -0.38, 1.5267),
    (-8.2, -0.55, 1.50332),
    (10.57, -0.05, None),
    (-5.05, -0.38, 1.60384),  # 15
    (-2.24, -0.55, 1.50332),
    (-12.83, -2.30558, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6157497A/embodiment-6")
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
