"""Lithography lens for 1:1 copies, 405 nm, f 2000, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4047  # um
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 249.886  # of the object

ROWS = [  # radius, thickness, index
    (4147.416, 40.075, 1.52973),  # 1
    (-358.736, 10.935, None),
    (245.004, 28.319, 1.52973),
    (522.59, 107.227, None),
    (96.118, 33.381, 1.49895),  # 5
    (268.605, 1.155, None),
    (80.601, 26.021, 1.50726),
    (279.428, 3.375, None),
    (340.818, 6.916, 1.59065),
    (49.175, 11.468, None),  # 10
    (60.172, 14.287, 1.49895),
    (55.864, 21.248, None),
    (INF, 21.248, None),
    (-55.864, 14.287, 1.49895),
    (-60.172, 11.468, None),  # 15
    (-49.175, 6.916, 1.59065),
    (-340.818, 3.375, None),
    (-279.428, 26.021, 1.50726),
    (-80.601, 1.155, None),
    (-268.605, 33.381, 1.49895),  # 20
    (-96.118, 107.227, None),
    (-522.59, 28.319, 1.52973),
    (-245.004, 10.935, None),
    (358.736, 40.075, 1.52973),
    (-4147.416, 249.887, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6813088B2/embodiment-1")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
