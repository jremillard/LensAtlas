"""Lithography lens for 365 nm, NA 0.57, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 38
EPD = 1.0  # no value depends on it
DISTANCE = 94.97557  # of the object

ROWS = [  # radius, thickness, index
    (758.59372, 18.01962, 1.66638),  # 1
    (273.07409, 8.0, None),
    (407.256, 34.43806, 1.53627),
    (-305.98082, 0.5, None),
    (200.0, 36.31512, 1.53627),  # 5
    (-950.8992, 0.5, None),
    (251.3567, 36.0, 1.53627),
    (-1111.201, 5.0, None),
    (-3000.0, 13.0, 1.66638),
    (103.53326, 19.34714, None),  # 10
    (583.43731, 21.86239, 1.53627),
    (-202.73262, 3.71513, None),
    (-389.0755, 13.0, 1.53627),
    (118.39346, 25.82991, None),
    (-119.29984, 13.0, 1.53627),  # 15
    (228.68065, 35.35939, None),
    (-118.78231, 15.61439, 1.53627),
    (-2000.0, 15.0, None),
    (-534.2197, 30.58806, 1.53627),
    (-172.96367, 0.5, None),  # 20
    (-3045.959, 30.55054, 1.53627),
    (-252.31005, 0.5, None),
    (787.95642, 31.3396, 1.53627),
    (-470.11486, 0.5, None),
    (429.05519, 31.10739, 1.53627),  # 25
    (-1033.561, 0.5, None),
    (276.54228, 29.82671, 1.53627),
    (3383.807, 0.5, None),
    (200.56082, 25.0, 1.53627),
    (149.82206, 51.17799, None),  # 30
    (191.38232, 25.0, 1.53627),
    (122.34204, 25.15581, None),
    (-276.65501, 13.0, 1.66638),
    (-597.90043, 9.14516, None),
    (-190.18194, 13.0, 1.66638),  # 35
    (360.79756, 3.7531, None),
    (434.45763, 13.0, 1.53627),
    (643.56408, 31.17056, None),
    (-951.39487, 20.0, 1.66638),
    (360.75541, 3.46004, None),  # 40
    (395.41239, 33.29191, 1.53627),
    (-229.24043, 0.5, None),
    (405.02177, 21.76952, 1.53627),
    (-1456.273, 0.5, None),
    (334.62149, 34.87065, 1.53627),  # 45
    (-316.02886, 8.19653, None),
    (-226.66975, 20.0, 1.66638),
    (-421.19119, 0.5, None),
    (245.00959, 27.62592, 1.53627),
    (-6478.644, 0.5, None),  # 50
    (118.64887, 24.82664, 1.53627),
    (182.84804, 0.5, None),
    (106.97354, 29.80517, 1.53627),
    (305.86346, 2.86446, None),
    (330.12685, 13.0, 1.66638),  # 55
    (65.69252, 7.67289, None),
    (76.63392, 29.80077, 1.53627),
    (-405.45793, 2.41289, None),
    (-314.04117, 20.4225, 1.53627),
    (1180.34006, 22.68864, None),  # 60
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835285A/table-1")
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
