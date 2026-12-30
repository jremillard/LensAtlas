"""Lithography lens for 365 nm, NA 0.6, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 38  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 90.225  # of the object

ROWS = [  # radius, thickness, index
    (6851.395, 8.182, 1.61298),  # 1
    (246.225, 16.906, None),
    (517.5681, 32.888, 1.61536),
    (-232.9077, 0.902, None),
    (146.8757, 26.59, 1.61536),  # 5
    (1911.955, 0.903, None),
    (169.5315, 22.084, 1.61536),
    (25178.6, 1.772, None),
    (-7266.279, 8.185, 1.61298),
    (84.3316, 16.652, None),  # 10
    (244.9699, 20.72, 1.48734),
    (-205.5097, 0.728, None),
    (-1728.434, 17.953, 1.61536),
    (98.4542, 23.685, None),
    (-111.0123, 8.182, 1.61536),  # 15
    (341.7017, 21.104, None),
    (-90.7405, 13.959, 1.61536),
    (1333.039, 0.902, None),
    (1304.85, 33.414, 1.48734),
    (-141.7484, 0.454, None),  # 20
    (-264.7716, 21.814, 1.61536),
    (-157.3343, 0.448, None),
    (-7516.365, 21.622, 1.61536),
    (-286.8157, 0.436, None),
    (366.7347, 26.507, 1.61536),  # 25
    (-706.3639, 29.739, None),
    (199.2807, 33.165, 1.61536),
    (-12995.79, 1.28, None),
    (201.9746, 22.333, 1.61536),
    (113.1426, 1.314, None),  # 30
    (110.8532, 19.043, 1.61298),
    (101.5754, 33.988, None),
    (-218.6237, 8.182, 1.61298),
    (221.9277, 22.697, None),
    (-124.6247, 14.409, 1.61298),  # 35
    (300.1276, 0.896, None),
    (297.2404, 20.937, 1.48734),
    (-466.9718, 25.139, None),
    (-485.0903, 23.045, 1.48734),
    (-163.4441, 0.445, None),  # 40
    (383.8778, 27.879, 1.48734),
    (-305.766, 0.447, None),
    (718.0262, 22.727, 1.61536),
    (-1333.938, 20.404, None),
    (-181.4212, 23.105, 1.61298),  # 45
    (-229.5785, 0.444, None),
    (427.7353, 22.727, 1.61536),
    (3021.201, 0.446, None),
    (146.0685, 32.017, 1.48734),
    (1070.177, 0.437, None),  # 50
    (112.8568, 32.142, 1.48734),
    (370.6126, 4.663, None),
    (716.627, 9.489, 1.61298),
    (80.6073, 5.583, None),
    (94.12, 23.149, 1.48734),  # 55
    (444.3578, 0.879, None),
    (246.5361, 23.314, 1.61298),
    (116.9019, 0.885, None),
    (72.8786, 41.314, 1.48734),
    (312.3751, 14.121, None),  # 60
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5781278A/table-2-1")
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
