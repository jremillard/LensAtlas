"""Lithography lens for 365 nm, NA 0.3, 1/2.5, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 35
EPD = 1.0  # no value depends on it
DISTANCE = 68.278  # of the object

ROWS = [  # radius, thickness, index
    (412.4222, 29.607, 1.53627),  # 1
    (-194.9125, 5.422, None),
    (-162.8459, 12.5, 1.66638),
    (267.2084, 2.921, None),
    (271.8309, 34.952, 1.53627),  # 5
    (-213.4911, 0.987, None),
    (266.2656, 26.766, 1.53627),
    (-468.7409, 4.375, None),
    (270.4805, 18.099, 1.53627),
    (135.8598, 16.655, None),  # 10
    (937.875, 16.667, 1.53627),
    (-4807.94, 0.833, None),
    (234.5026, 23.371, 1.53627),
    (111.3855, 24.221, None),
    (-175.0, 12.5, 1.53627),  # 15
    (267.3503, 62.757, None),
    (-194.6379, 16.307, 1.66638),
    (-261.811, 16.666, None),
    (-169.1972, 29.165, 1.53627),
    (-166.7514, 0.833, None),  # 20
    (-3759.37, 20.038, 1.53627),
    (-345.5933, 0.833, None),
    (996.1417, 26.307, 1.53627),
    (-276.466, 0.833, None),
    (191.6667, 28.348, 1.53627),  # 25
    (-2773.83, 0.833, None),
    (213.331, 18.065, 1.53627),
    (570.8902, 0.833, None),
    (171.5888, 18.299, 1.53627),
    (230.1838, 17.084, None),  # 30
    (-1808.22, 24.761, 1.53627),
    (85.0461, 14.955, None),
    (-242.2847, 12.5, 1.66638),
    (227.9011, 13.36, None),
    (INF, 10.891, None),  # 35
    (-117.1621, 12.5, 1.66638),
    (-846.9536, 12.5, None),
    (-264.5842, 20.833, 1.53627),
    (-152.1755, 13.063, None),
    (-2730.03, 27.827, 1.53627),  # 40
    (-200.3783, 1.246, None),
    (363.0091, 23.528, 1.53627),
    (-409.7989, 0.833, None),
    (191.3014, 28.174, 1.53627),
    (-801.743, 7.18, None),  # 45
    (-346.4386, 12.5, 1.66638),
    (218.5468, 3.51, None),
    (229.2437, 19.004, 1.53627),
    (1794.8, 0.833, None),
    (203.1685, 27.146, 1.53627),  # 50
    (-500.0, 83.333, None),
    (333.297, 12.5, 1.53627),
    (-1423.25, 6.96, None),
    (-153.2454, 12.5, 1.53627),
    (96.292, 0.833, None),  # 55
    (66.7883, 18.011, 1.53627),
    (450.42, 23.366, None),  # 57
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6084723A/embodiment-1")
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
