"""Exposure system for 1:1 copies, Dyson type, NA 0.1, embodiment 4. Optiland 0.7.1.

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
DISTANCE = 2.14  # of the object

ROWS = [  # radius, thickness, index
    (27.29, 0.52, 1.50332),  # 1
    (-2.91, 0.05, None),
    (-2.82, 0.33, 1.60384),
    (7.51, 0.08, None),
    (7.26, 0.55, 1.50332),  # 5
    (-7.27, 0.05, None),
    (24.14, 0.47, 1.60384),
    (-7.46, 5.4, None),
    (15.84, 0.33, 1.5267),
    (10.07, 1.14, None),  # 10
    (-11.18, -1.14, "mirror"),
    (10.07, -0.33, 1.5267),
    (15.84, -5.4, None),
    (-7.46, -0.47, 1.60384),
    (24.14, -0.05, None),  # 15
    (-7.27, -0.55, 1.50332),
    (7.26, -0.08, None),
    (7.51, -0.33, 1.60384),
    (-2.82, -0.05, None),
    (-2.91, -0.52, 1.50332),  # 20
    (27.29, -2.139691, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6157497A/embodiment-4")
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
