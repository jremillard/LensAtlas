"""Lithography lens for 248 nm, NA 0.7, 1/6, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 83.000535  # of the object

ROWS = [  # radius, thickness, index
    (686.53294, 30.020013, 1.508379),  # 1
    (-789.25424, 16.381386, None),
    (825.77271, 28.77149, 1.508379),
    (-957.97485, 9.84748, None),
    (469.23834, 27.958027, 1.508379),  # 5
    (-845.15494, 4.630522, None),
    (386.57088, 27.224381, 1.508379),
    (-886.11409, 1.545138, None),
    (431.03419, 18.0, 1.508379),
    (122.78504, 26.080468, None),  # 10
    (-254.74058, 15.0, 1.508379),
    (155.17391, 33.737108, None),
    (INF, 15.0, 1.508379),
    (183.75734, 32.313791, None),
    (-142.80488, 18.0, 1.508379),  # 15
    (-1397.70303, 11.225352, None),
    (-327.93839, 30.327165, 1.508379),
    (-193.6369, 1.282399, None),
    (INF, 26.198878, 1.508379),
    (-306.33348, 1.309771, None),  # 20
    (1885.14284, 26.43691, 1.508379),
    (-406.54026, 1.423718, None),
    (1331.44028, 32.03812, 1.508379),
    (-322.51451, 1.0, None),
    (284.43218, 25.0, 1.508379),  # 25
    (957.16807, 1.007163, None),
    (183.81954, 39.315171, 1.508379),
    (497.43587, 5.551074, None),
    (1281.23768, 20.0, 1.508379),
    (123.65372, 29.06713, None),  # 30
    (-352.61413, 15.0, 1.508379),
    (164.3728, 41.880423, None),
    (-116.25358, 20.0, 1.508379),
    (-1829.99324, 15.473388, None),
    (-493.43834, 51.20686, 1.508379),  # 35
    (-186.63942, 22.310679, None),
    (INF, 10.565356, None),
    (INF, 31.752369, 1.508379),
    (-327.73859, 1.0, None),
    (2176.29725, 26.543695, 1.508379),  # 40
    (-524.29479, 1.0, None),
    (435.91369, 25.0, 1.508379),
    (238.64932, 11.986236, None),
    (311.03251, 48.311508, 1.508379),
    (-480.92179, 1.0, None),  # 45
    (255.95846, 27.554266, 1.508379),
    (698.32815, 1.0, None),
    (156.1597, 29.378737, 1.508379),
    (264.1131, 1.0, None),
    (87.94823, 43.250545, 1.508379),  # 50
    (62.76432, 30.385263, None),
    (189.89004, 25.024362, 1.508379),
    (1764.06457, 1.018225, None),
    (311.01556, 12.5, 1.508379),
    (55.17186, 1.0, None),  # 55
    (48.57761, 28.624116, 1.508379),
    (1036.92348, 12.535329, None),  # 57
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5986824A/embodiment-3")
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
