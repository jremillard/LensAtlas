"""Microscope for two magnifications at once, the low one, 1.1x, NA 0.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 24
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
    (22.0184, 110.0, None),
    (INF, 10.0, 1.57133),  # 15
    (-134.371, 2.0, None),
    (75.332, 14.0, 1.6935),
    (-96.6849, 8.5, 1.80518),
    (532.9434, 74.015, None),
    (INF, 30.7839, None),  # 20
    (-44.5487, 6.5, 1.7865),
    (INF, 10.2, 1.80518),
    (-54.1067, 173.6988, None),
    (INF, 20.0, None),
    (-18.8543, 3.0, 1.7552),  # 25
    (1806.6668, 11.0, 1.456),
    (-26.7759, 1.0, None),
    (-202.5286, 7.0, 1.6935),
    (-39.6074, 1.0, None),
    (126.4046, 9.0, 1.834),  # 30
    (-236.7358, 86.813, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6075646A/low-magnification")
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
