"""Lithography lens for 1:1 copies, 405 nm, f 1000, embodiment 4. Optiland 0.7.1.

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
DISTANCE = 138.175  # of the object

ROWS = [  # radius, thickness, index
    (251.184, 15.704, 1.52975),  # 1
    (-179.532, 5.714, None),
    (152.491, 10.547, 1.52975),
    (484.572, 32.961, None),
    (-898.824, 14.867, 1.49898),  # 5
    (327.806, 8.576, None),
    (36.384, 10.335, 1.49898),
    (112.966, 0.529, None),
    (31.643, 9.156, 1.50726),
    (104.847, 2.211, None),  # 10
    (168.708, 3.541, 1.63776),
    (20.07, 19.414, None),
    (INF, 19.414, None),
    (-20.07, 3.541, 1.63776),
    (-168.708, 2.211, None),  # 15
    (-104.847, 9.156, 1.50726),
    (-31.643, 0.529, None),
    (-112.966, 10.335, 1.49898),
    (-36.384, 8.576, None),
    (-327.806, 14.867, 1.49898),  # 20
    (898.824, 32.961, None),
    (-484.572, 10.547, 1.52975),
    (-152.491, 5.714, None),
    (179.532, 15.704, 1.52975),
    (-251.184, 138.175, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6816236B2/embodiment-4")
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
