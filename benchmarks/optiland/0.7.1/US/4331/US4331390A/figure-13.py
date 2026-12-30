"""Copying system for microcircuits, 1:1, F/2, with one common center, figure 13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 2.5  # of the object

ROWS = [  # radius, thickness, index
    (-2.5, 0.9665, 1.5),  # 1
    (-3.4665, 2.2446, None),
    (-5.7111, -2.2446, "mirror"),
    (-3.4665, -0.9665, 1.5),
    (-2.5, -0.1303, None),  # 5
    (-2.3697, 0.1303, "mirror"),
    (-2.5, 0.9665, 1.5),
    (-3.4665, 2.2446, None),
    (-5.7111, -2.2446, "mirror"),
    (-3.4665, -0.9665, 1.5),  # 10
    (-2.5, -2.5, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4331390A/figure-13")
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
