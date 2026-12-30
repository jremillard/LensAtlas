"""Lithography lens with a concave mirror, 193 nm, NA 0.6, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1934  # um
STOP = 23
EPD = 1.0  # no value depends on it
DISTANCE = 96.384  # of the object

ROWS = [  # radius, thickness, index
    (1566.352, 33.601, 1.56019),  # 1
    (-258.445, 42.686, None),
    (-303.358, 35.0, 1.50138),
    (254.513, 39.688, None),
    (408.129, 35.0, 1.56019),  # 5
    (-292.562, 0.5, None),
    (238.98, 28.106, 1.56019),
    (177.718, 35.52, None),
    (236.585, 35.0, 1.56019),
    (258.786, 35.249, None),  # 10
    (-1574.83, 35.0, 1.56019),
    (-195.65, 0.5, None),
    (-220.429, 25.0, 1.50138),
    (228.713, 7.071, None),
    (380.419, 35.0, 1.56019),  # 15
    (274.848, 10.847, None),
    (INF, 170.0, 1.56019),
    (INF, 10.0, None),
    (-644.053, -10.0, "mirror"),
    (INF, -85.0, 1.56019),  # 20
    (INF, 85.0, "mirror"),
    (INF, 10.0, None),
    (INF, 16.475, None),
    (-240.493, 27.541, 1.56019),
    (609.289, 0.5, None),  # 25
    (648.361, 39.879, 1.50138),
    (-161.54, 0.5, None),
    (-161.204, 15.0, 1.56019),
    (432.174, 2.34, None),
    (513.767, 39.791, 1.50138),  # 30
    (-245.896, 0.5, None),
    (397.672, 35.0, 1.50138),
    (-1373.4, 0.5, None),
    (350.822, 28.205, 1.50138),
    (-1504.43, 0.5, None),  # 35
    (152.096, 44.808, 1.50138),
    (-3015.12, 0.546, None),
    (-3831.93, 15.302, 1.56019),
    (292.927, 0.657, None),
    (122.588, 34.934, 1.50138),  # 40
    (1224.997, 0.539, None),
    (1218.161, 15.188, 1.56019),
    (74.562, 8.605, None),
    (108.074, 35.0, 1.56019),
    (377.013, 1.406, None),  # 45
    (259.877, 35.0, 1.56019),
    (767.722, 15.0, None),  # 47
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668672A/table-3-1")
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
