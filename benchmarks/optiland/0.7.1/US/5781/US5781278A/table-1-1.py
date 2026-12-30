"""Lithography lens for 365 nm, NA 0.6, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 36  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 83.64  # of the object

ROWS = [  # radius, thickness, index
    (12677.136, 8.182, 1.61298),  # 1
    (293.4978, 19.777, None),
    (733.0945, 19.908, 1.61536),
    (-276.2965, 0.902, None),
    (160.5226, 27.774, 1.61536),  # 5
    (-1121.887, 0.903, None),
    (197.0142, 19.561, 1.61536),
    (-5123.833, 3.68, None),
    (-808.8663, 8.321, 1.61298),
    (97.3205, 17.113, None),  # 10
    (508.6693, 17.637, 1.48734),
    (-209.314, 0.728, None),
    (1018.142, 26.122, 1.61536),
    (104.9497, 21.817, None),
    (-133.4481, 8.182, 1.61536),  # 15
    (294.1678, 23.755, None),
    (-83.4305, 16.32, 1.61536),
    (INF, 1.504, None),
    (-17955.912, 33.996, 1.48734),
    (-144.4431, 0.454, None),  # 20
    (-282.6077, 22.793, 1.61536),
    (-150.7697, 0.448, None),
    (12827.403, 22.385, 1.61536),
    (-312.1358, 0.436, None),
    (254.9928, 31.655, 1.61536),  # 25
    (-1227.045, 31.029, None),
    (292.1926, 35.591, 1.61536),
    (12400.116, 1.598, None),
    (155.6453, 41.806, 1.61298),
    (102.2932, 24.043, None),  # 30
    (-292.688, 8.182, 1.61298),
    (175.8594, 23.488, None),
    (-109.0332, 20.202, 1.61298),
    (298.658, 0.896, None),
    (288.8583, 26.185, 1.48734),  # 35
    (-14594.326, 20.767, None),
    (-1255.597, 24.418, 1.48734),
    (-160.4655, 0.445, None),
    (371.749, 26.93, 1.48734),
    (-316.7563, 0.447, None),  # 40
    (589.2451, 22.727, 1.61536),
    (-1496.002, 19.748, None),
    (-181.9479, 19.374, 1.61298),
    (-235.3947, 0.444, None),
    (573.561, 22.727, 1.61536),  # 45
    (1738.076, 0.446, None),
    (150.2531, 32.718, 1.48734),
    (4993.174, 0.437, None),
    (112.2373, 27.348, 1.48734),
    (367.9341, 5.301, None),  # 50
    (835.315, 8.182, 1.61298),
    (84.4017, 4.924, None),
    (95.5273, 19.397, 1.48734),
    (254.9529, 0.879, None),
    (146.2194, 46.552, 1.61298),  # 55
    (99.6039, 0.885, None),
    (67.5095, 29.77, 1.48734),
    (301.6801, 14.121, None),  # 58
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5781278A/table-1-1")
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
