"""Lithography lens for 1:1 copies, 405 nm, f 2000, embodiment 2. Optiland 0.7.1.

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
DISTANCE = 253.382  # of the object

ROWS = [  # radius, thickness, index
    (4260.221, 40.415, 1.52975),  # 1
    (-361.76, 11.226, None),
    (248.823, 28.852, 1.52975),
    (525.814, 108.214, None),
    (96.813, 32.944, 1.49898),  # 5
    (270.445, 1.123, None),
    (81.77, 25.195, 1.50726),
    (276.381, 3.799, None),
    (336.915, 7.858, 1.59064),
    (49.854, 12.344, None),  # 10
    (60.815, 14.697, 1.49898),
    (56.364, 21.201, None),
    (INF, 21.201, None),
    (-56.364, 14.697, 1.49898),
    (-60.815, 12.344, None),  # 15
    (-49.854, 7.858, 1.59064),
    (-336.915, 3.799, None),
    (-276.381, 25.195, 1.50726),
    (-81.77, 1.123, None),
    (-270.445, 32.944, 1.49898),  # 20
    (-96.813, 108.214, None),
    (-525.814, 28.852, 1.52975),
    (-248.823, 11.226, None),
    (361.76, 40.415, 1.52975),
    (-4260.221, 253.382, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6813088B2/embodiment-2")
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
