"""Lithography lens for 248 nm, NA 0.7, 1/4, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 35
EPD = 1.0  # no value depends on it
DISTANCE = 92.999777  # of the object

ROWS = [  # radius, thickness, index
    (INF, 24.729516, 1.508379),  # 1
    (-289.7698, 0.611721, None),
    (340.7777, 21.295436, 1.508379),
    (-1113.00903, 0.697787, None),
    (239.14655, 21.963611, 1.508379),  # 5
    (-1914.26381, 0.5, None),
    (284.65574, 18.0, 1.508379),
    (108.87196, 21.313869, None),
    (-507.02565, 12.5, 1.508379),
    (154.48689, 37.462553, None),  # 10
    (-193.43441, 12.5, 1.508379),
    (1336.94963, 24.818545, None),
    (-124.90781, 18.0, 1.508379),
    (-623.38366, 10.265845, None),
    (-238.98236, 32.271981, 1.508379),  # 15
    (-163.47761, 0.5, None),
    (-889.19487, 32.605338, 1.508379),
    (-238.08656, 1.043433, None),
    (1737.55771, 43.05904, 1.508379),
    (-282.81729, 0.5, None),  # 20
    (461.58616, 41.018603, 1.508379),
    (-568.75787, 0.5, None),
    (319.39892, 23.848667, 1.508379),
    (817.64562, 0.5, None),
    (194.52398, 45.508712, 1.508379),  # 25
    (326.82142, 7.992541, None),
    (767.80357, 22.0, 1.508379),
    (132.63856, 35.629375, None),
    (-238.48643, 18.0, 1.508379),
    (170.83985, 47.194956, None),  # 30
    (-135.5646, 22.0, 1.508379),
    (-1715.56407, 15.62695, None),
    (-482.69013, 49.373979, 1.508379),
    (-193.34448, 18.789661, None),
    (INF, 15.0, None),  # 35
    (INF, 31.657796, 1.508379),
    (-350.623, 0.5, None),
    (1379.62016, 27.105727, 1.508379),
    (-693.79419, 0.5, None),
    (368.84674, 30.0, 1.508379),  # 40
    (255.93485, 15.15659, None),
    (446.84164, 45.821503, 1.508379),
    (-441.30108, 0.5, None),
    (260.34308, 29.188126, 1.508379),
    (724.80453, 0.5, None),  # 45
    (125.66145, 38.154054, 1.508379),
    (201.01694, 0.5, None),
    (95.89268, 38.414327, 1.508379),
    (63.65515, 32.68776, None),
    (388.03305, 20.139182, 1.508379),  # 50
    (2328.36225, 0.5, None),
    (179.77412, 18.0, 1.508379),
    (56.38618, 0.5, None),
    (48.22876, 23.332388, 1.508379),
    (563.63845, 16.220579, None),  # 55
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5986824A/embodiment-1")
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
