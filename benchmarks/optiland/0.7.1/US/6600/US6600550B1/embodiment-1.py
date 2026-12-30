"""Lithography lens for 365 nm, NA 0.52, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 109.413  # of the object

ROWS = [  # radius, thickness, index
    (791.172, 22.5, 1.61265),  # 1
    (273.34, 2.002, None),
    (281.205, 39.197, 1.46393),
    (-573.625, 1.0, None),
    (408.697, 29.644, 1.46393),  # 5
    (-1006.144, 1.0, None),
    (256.563, 31.008, 1.61548),
    (353422.707, 1.0, None),
    (229.781, 22.0, 1.61548),
    (126.728, 20.093, None),  # 10
    (427.536, 16.97, 1.61548),
    (2267.8, 1.0, None),
    (1593.511, 15.0, 1.46393),
    (132.558, 19.701, None),
    (-2800.719, 15.0, 1.46393),  # 15
    (175.474, 23.961, None),
    (-206.113, 21.55, 1.46393),
    (448.714, 30.024, None),
    (-125.627, 15.558, 1.61265),
    (-1175.913, 1.021, None),  # 20
    (-30644.154, 43.644, 1.46393),
    (-162.388, 1.0, None),
    (-485.437, 28.225, 1.61548),
    (-224.099, 1.0, None),
    (-52602.941, 27.218, 1.61548),  # 25
    (-430.357, 1.0, None),
    (590.071, 26.973, 1.61548),
    (-1690.697, 1.0, None),
    (193.801, 40.14, 1.61548),
    (947.195, 1.011, None),  # 30
    (195.275, 27.215, 1.46393),
    (415.942, 4.998, None),
    (630.902, 20.876, 1.61548),
    (117.985, 32.235, None),
    (-413.023, 16.361, 1.61265),  # 35
    (225.0, 31.048, None),
    (-142.68, 15.191, 1.61265),
    (-1025.728, 46.006, None),
    (INF, 23.378, None),
    (-572.302, 29.649, 1.46393),  # 40
    (-211.448, 1.002, None),
    (2551.876, 32.925, 1.46393),
    (-322.186, 1.0, None),
    (455.025, 37.078, 1.61548),
    (-625.089, 10.526, None),  # 45
    (-346.114, 21.0, 1.61265),
    (-892.299, 3.534, None),
    (340.241, 42.451, 1.46393),
    (-739.127, 1.0, None),
    (223.537, 31.457, 1.46393),  # 50
    (687.322, 1.0, None),
    (161.128, 34.948, 1.46393),
    (539.668, 7.139, None),
    (2184.705, 17.0, 1.61265),
    (114.581, 7.667, None),  # 55
    (143.093, 44.064, 1.46393),
    (INF, 11.847, None),
    (907.505, 30.94, 1.47458),
    (106.724, 3.066, None),
    (77.523, 26.699, 1.46393),  # 60
    (1684.716, 26.848, None),  # 61
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6600550B1/embodiment-1")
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
