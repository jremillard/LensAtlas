"""Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it
DISTANCE = 2.6936  # of the object

ROWS = [  # radius, thickness, index
    (416.1907, 15.6, 1.5085507),  # 1
    (-352.6095, 0.1, None),
    (216.3507, 9.9996, 1.5085507),
    (-9143.0, 100.0, None),
    (-165.0775, 6.0, 1.5085507),  # 5
    (-141.8095, 6.4339, None),
    (-544.5087, 9.0, 1.5085507),
    (276.6342, 158.9991, None),
    (-106.1731, 5.0, 1.5085507),
    (-221.0308, 95.9982, None),  # 10
    (7177.482, 15.0, 1.5085507),
    (-235.2796, 3.0, None),
    (-253.3041, 15.0, 1.5085507),
    (-367.28, 18.0, None),
    (INF, 75.0, 1.5085507),  # 15
    (INF, 75.0, 1.5085507),
    (INF, 24.0, None),
    (-322.0703, -24.0, "mirror"),
    (INF, -75.0, 1.5085507),
    (INF, -75.0, 1.5085507),  # 20
    (INF, -9.0, None),
    (267.7909, -15.0, 1.5085507),
    (313.664, -1.0, None),
    (-80.2329, -16.4981, 1.5085507),
    (-328.6877, -5.8627, None),  # 25
    (-110.6656, -18.0, 1.5085507),
    (-56.8994, -4.8224, None),
    (-65.4243, -18.0, 1.5085507),
    (425.502, -1.5, None),
    (212.3753, -3.0, 1.5085507),  # 30
    (756.9179, -0.7043, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5241423A/table-1")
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
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
