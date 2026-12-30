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
DISTANCE = 266.899  # of the object

ROWS = [  # radius, thickness, index
    (-1920.323, 39.661, 1.52975),  # 1
    (-397.408, 9.167, None),
    (340.717, 31.982, 1.52975),
    (-6343.752, 54.201, None),
    (941.954, 36.208, 1.49898),  # 5
    (-2082.215, 2.866, None),
    (103.072, 35.941, 1.49898),
    (239.242, 0.496, None),
    (97.608, 33.813, 1.50726),
    (176.588, 9.681, None),  # 10
    (228.465, 5.949, 1.65072),
    (53.432, 40.818, None),
    (INF, 40.818, None),
    (-53.432, 5.949, 1.65072),
    (-228.465, 9.681, None),  # 15
    (-176.588, 33.813, 1.50726),
    (-97.608, 0.496, None),
    (-239.242, 35.941, 1.49898),
    (-103.072, 2.866, None),
    (2082.215, 36.208, 1.49898),  # 20
    (-941.954, 54.201, None),
    (6343.752, 31.982, 1.52975),
    (-340.717, 9.167, None),
    (397.408, 39.661, 1.52975),
    (1920.323, 266.898, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6816236B2/embodiment-2")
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
