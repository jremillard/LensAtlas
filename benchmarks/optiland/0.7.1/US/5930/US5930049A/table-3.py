"""Lithography lens for 365 nm, NA 0.615, embodiment 2. Optiland 0.7.1.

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
DISTANCE = 89.961695  # of the object

ROWS = [  # radius, thickness, index
    (750.16279, 31.5, 1.615481),  # 1
    (-220.0, 1.0, None),
    (-218.06788, 15.0, 1.612652),
    (325.9757, 5.5, None),
    (491.19195, 29.0, 1.488581),  # 5
    (-347.17405, 0.5, None),
    (209.56408, 29.0, 1.615481),
    (-2963.85079, 0.1, None),
    (240.78134, 32.64374, 1.612652),
    (117.46219, 14.5, None),  # 10
    (244.32765, 34.45279, 1.615481),
    (-460.28921, 0.5, None),
    (INF, 14.0, 1.488581),
    (111.22015, 22.5, None),
    (-345.82103, 11.0, 1.488581),  # 15
    (166.18604, 40.292246, None),
    (-139.6088, 19.485492, 1.615481),
    (INF, 11.087291, None),
    (-687.60891, 50.004491, 1.615481),
    (-179.90164, 13.955924, None),  # 20
    (-133.90676, 30.456495, 1.615481),
    (-169.00248, 0.21135, None),
    (-768.89404, 24.230173, 1.615481),
    (-367.90453, 0.697066, None),
    (589.13165, 28.0, 1.615481),  # 25
    (-665.24739, 1.0, None),
    (294.16305, 27.5, 1.615481),
    (-8769.55173, 5.0, None),
    (253.91512, 62.624436, 1.615481),
    (263.05747, 5.5, None),  # 30
    (376.43451, 16.0, 1.612652),
    (127.23648, 31.365482, None),
    (-239.44157, 18.177545, 1.615481),
    (377.83226, 25.803559, None),
    (-128.22564, 24.700973, 1.612652),  # 35
    (-4833.52939, 1.375434, None),
    (-4745.08654, 38.0, 1.488581),
    (-185.32072, 4.501154, None),
    (INF, 10.0, None),
    (-1309.89752, 22.5, 1.488581),  # 40
    (-258.91713, 0.5, None),
    (494.92084, 36.2, 1.615481),
    (-358.82852, 7.0, None),
    (-257.60152, 22.5, 1.612652),
    (-419.07467, 0.5, None),  # 45
    (505.02516, 22.5, 1.612652),
    (272.40529, 4.5, None),
    (317.61979, 35.0, 1.488581),
    (-792.8984, 0.5, None),
    (218.71786, 28.962888, 1.488581),  # 50
    (662.60545, 0.5, None),
    (161.06828, 28.860652, 1.488581),
    (349.22176, 0.5, None),
    (140.5253, 40.5, 1.488581),
    (1115.07674, 1.2, None),  # 55
    (1121.39823, 27.157998, 1.612652),
    (78.14303, 25.119961, None),
    (83.95729, 61.871165, 1.615481),
    (610.60171, 18.5, None),  # 59
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5930049A/table-3")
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
