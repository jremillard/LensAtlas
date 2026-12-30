"""Lithography lens for 248 nm, NA 0.55, 1/5, embodiment 1. Optiland 0.7.1.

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
DISTANCE = 105.33208  # of the object

ROWS = [  # radius, thickness, index
    (-821.9192, 23.0, 1.50839),  # 1
    (-391.93385, 20.81278, None),
    (334.30413, 20.0, 1.50839),
    (239.01947, 7.92536, None),
    (267.66514, 28.0, 1.50839),  # 5
    (-618.41676, 1.0475, None),
    (337.90351, 23.0, 1.50839),
    (-1279.67, 0.97572, None),
    (200.03116, 24.0, 1.50839),
    (105.22457, 22.04713, None),  # 10
    (219.65515, 26.0, 1.50839),
    (-546.12474, 1.10686, None),
    (4788.40002, 17.0, 1.50839),
    (125.70412, 20.767, None),
    (-381.5261, 12.9, 1.50839),  # 15
    (134.364, 26.88549, None),
    (-127.38724, 15.0, 1.50839),
    (433.13808, 52.33906, None),
    (1260.83, 35.0, 1.50839),
    (-178.61526, 14.91509, None),  # 20
    (-129.71674, 22.8, 1.50839),
    (-202.88016, 2.79782, None),
    (-4128.12, 27.0, 1.50839),
    (-299.28737, 2.87255, None),
    (556.52963, 28.0, 1.50839),  # 25
    (-928.16848, 2.4978, None),
    (367.82207, 30.0, 1.50839),
    (-4438.51001, 1.64701, None),
    (220.29374, 31.0, 1.50839),
    (-1698.69, 3.60527, None),  # 30
    (4987.07001, 21.0, 1.50839),
    (146.02635, 11.7689, None),
    (216.75649, 17.0, 1.50839),
    (161.0129, 31.54706, None),
    (-206.90673, 15.9, 1.50839),  # 35
    (309.12541, 42.08, None),
    (INF, 14.01046, None),
    (-183.11187, 18.0, 1.50839),
    (-894.1744, 6.28784, None),
    (-409.02115, 23.0, 1.50839),  # 40
    (-215.49999, 1.14438, None),
    (3139.57999, 23.0, 1.50839),
    (-320.84882, 2.92283, None),
    (445.47649, 38.0, 1.50839),
    (-348.3738, 11.43498, None),  # 45
    (-229.01731, 27.0, 1.50839),
    (-352.88961, 1.10071, None),
    (370.91242, 25.0, 1.50839),
    (-3446.41, 4.83032, None),
    (178.3545, 32.0, 1.50839),  # 50
    (471.60399, 3.29194, None),
    (137.85195, 39.9, 1.50839),
    (331.09797, 9.82671, None),
    (520.77561, 23.0, 1.50839),
    (80.26937, 7.04896, None),  # 55
    (90.74309, 71.0, 1.50839),
    (1836.49001, 28.62263, None),  # 57
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6104544A/embodiment-1")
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
