"""Microscope for two magnifications at once, the high one, 10x, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 32.53  # of the object

ROWS = [  # radius, thickness, index
    (-3091.4265, 7.0, 1.883),  # 1
    (-36.2706, 1.1591, None),
    (175.0, 3.875, 1.74),
    (29.4149, 9.5, 1.456),
    (-69.206, 0.75, None),  # 5
    (130.0, 9.7, 1.456),
    (-37.6007, 3.875, 1.74),
    (-150.0, 0.765, None),
    (21.9699, 21.8609, 1.497),
    (-34.3172, 4.25, 1.6445),  # 10
    (14.1316, 5.8713, None),
    (20.7081, 8.85, 1.80518),
    (-99.8331, 2.5, 1.66998),
    (22.0184, 186.0, None),
    (39.802, 6.3, 1.48749),  # 15
    (14122.7431, 0.5, None),
    (38.1671, 8.0, 1.497),
    (-2533.7456, 4.0, None),
    (-165.5936, 2.7, 1.67003),
    (26.2271, 152.0121, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6075646A/high-magnification")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
