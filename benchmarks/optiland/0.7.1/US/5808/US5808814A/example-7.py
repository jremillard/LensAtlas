"""Lithography lens for 248 nm, NA 0.6, example 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 35
EPD = 1.0  # no value depends on it
DISTANCE = 101.315  # of the object

ROWS = [  # radius, thickness, index
    (406.8004, 13.2, 1.50839),  # 1
    (261.7001, 7.79, None),
    (419.3418, 22.077, 1.50839),
    (-487.5762, 0.888, None),
    (302.6092, 22.271, 1.50839),  # 5
    (-970.5439, 0.5, None),
    (188.3639, 24.131, 1.50839),
    (INF, 0.5, None),
    (156.4066, 13.2, 1.50839),
    (91.4023, 11.07, None),  # 10
    (176.174, 13.242, 1.50839),
    (98.5191, 18.147, None),
    (486.4538, 13.2, 1.50839),
    (128.3436, 19.474, None),
    (-148.9359, 13.2, 1.50839),  # 15
    (282.0349, 21.168, None),
    (-113.3427, 13.205, 1.50839),
    (-591.5183, 9.481, None),
    (-241.0986, 20.757, 1.50839),
    (-149.1301, 1.343, None),  # 20
    (-767.1261, 25.531, 1.50839),
    (-208.1746, 0.5, None),
    (496.175, 40.582, 1.50839),
    (-251.6479, 0.5, None),
    (250.5406, 36.133, 1.50839),  # 25
    (-915.0211, 0.509, None),
    (215.217, 23.766, 1.50839),
    (566.5459, 0.947, None),
    (163.9259, 32.534, 1.50839),
    (104.2115, 32.16, None),  # 30
    (-237.2329, 14.394, 1.50839),
    (142.3397, 30.267, None),
    (-135.256, 14.803, 1.50839),
    (772.2937, 29.959, None),
    (INF, 21.994, None),  # 35
    (-1226.2055, 25.988, 1.50839),
    (-204.8952, 0.5, None),
    (734.4489, 26.659, 1.50839),
    (-430.4449, 0.5, None),
    (314.3788, 33.736, 1.50839),  # 40
    (-613.8078, 15.134, None),
    (-224.8719, 13.2, 1.50839),
    (-362.5427, 1.771, None),
    (321.3405, 36.356, 1.50839),
    (-462.8995, 0.5, None),  # 45
    (121.8532, 37.127, 1.50839),
    (444.1222, 0.5, None),
    (107.2585, 22.132, 1.50839),
    (149.325, 12.346, None),
    (1314.4992, 13.555, 1.50839),  # 50
    (60.233, 10.045, None),
    (92.2038, 25.386, 1.50839),
    (66.7739, 1.132, None),
    (52.6255, 21.574, 1.50839),
    (1108.853, 17.121, None),  # 55
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808814A/example-7")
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
