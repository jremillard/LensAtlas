"""Lithography lens for 248 nm, NA 0.55, 1/5, embodiment 2. Optiland 0.7.1.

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
DISTANCE = 103.54346  # of the object

ROWS = [  # radius, thickness, index
    (-2191.4599, 23.0, 1.50839),  # 1
    (-443.19378, 18.81278, None),
    (372.47246, 20.0, 1.50839),
    (259.89086, 7.92536, None),
    (296.05557, 26.0, 1.50839),  # 5
    (-527.24081, 1.0475, None),
    (478.04893, 27.0, 1.50839),
    (-948.34609, 0.97572, None),
    (210.20717, 24.0, 1.50839),
    (107.85292, 24.04713, None),  # 10
    (214.186, 26.0, 1.50839),
    (-438.52759, 1.10686, None),
    (-1434.49001, 17.0, 1.50839),
    (132.17373, 18.767, None),
    (-370.22109, 12.9, 1.50839),  # 15
    (137.36441, 26.88549, None),
    (-131.18161, 15.0, 1.50839),
    (450.35044, 53.03407, None),
    (1459.21001, 35.0, 1.50839),
    (-182.99101, 14.91509, None),  # 20
    (-132.88561, 22.8, 1.50839),
    (-199.28914, 2.79782, None),
    (-5536.72998, 27.0, 1.50839),
    (-310.674563, 2.87255, None),
    (528.12523, 28.0, 1.50839),  # 25
    (-1200.55, 2.4978, None),
    (320.15215, 30.0, 1.50839),
    (-2820.19, 1.64701, None),
    (239.46093, 31.0, 1.50839),
    (-2425.69, 5.60527, None),  # 30
    (INF, 21.0, 1.50839),
    (148.13116, 9.7689, None),
    (207.41773, 17.0, 1.50839),
    (155.42831, 31.54706, None),
    (-218.29971, 15.9, 1.50839),  # 35
    (304.21175, 41.94, None),
    (INF, 14.80759, None),
    (-175.66635, 18.0, 1.50839),
    (-1130.86, 6.28784, None),
    (-485.73656, 23.0, 1.50839),  # 40
    (-216.43349, 1.14438, None),
    (2806.14999, 23.0, 1.50839),
    (-316.0062, 2.92283, None),
    (437.4341, 38.0, 1.50839),
    (-355.32964, 11.43498, None),  # 45
    (-235.73758, 27.0, 1.50839),
    (-360.50104, 1.10071, None),
    (410.57953, 25.0, 1.50839),
    (-3698.22, 4.83032, None),
    (178.15299, 32.0, 1.50839),  # 50
    (506.53177, 3.29194, None),
    (137.46544, 39.9, 1.50839),
    (328.51597, 9.82671, None),
    (544.32105, 23.0, 1.50839),
    (81.70638, 7.04896, None),  # 55
    (92.8152, 34.0, 1.50839),
    (511.57718, 2.0, None),
    (482.15006, 35.0, 1.50839),
    (1631.3, 29.06029, None),  # 59
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6104544A/embodiment-2")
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
