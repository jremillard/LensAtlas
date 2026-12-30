"""Lithography lens for 365 nm, NA 0.52, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 118.644  # of the object

ROWS = [  # radius, thickness, index
    (941.026, 22.5, 1.61265),  # 1
    (272.099, 3.595, None),
    (284.53, 40.119, 1.61548),
    (-566.773, 1.0, None),
    (360.087, 28.872, 1.46393),  # 5
    (-1929.907, 1.0, None),
    (238.718, 30.104, 1.46393),
    (2940.465, 1.0, None),
    (204.278, 22.0, 1.61548),
    (120.726, 17.69, None),  # 10
    (309.472, 20.146, 1.61548),
    (137.672, 20.805, None),
    (11217.354, 18.11, 1.46393),
    (177.433, 25.429, None),
    (-208.043, 21.55, 1.46393),  # 15
    (431.365, 30.552, None),
    (-124.35, 15.425, 1.61265),
    (-1043.973, 2.023, None),
    (-9400.162, 44.515, 1.46393),
    (-163.499, 1.973, None),  # 20
    (-504.731, 29.105, 1.61548),
    (-228.074, 1.0, None),
    (-43550.511, 28.097, 1.61548),
    (-429.738, 1.0, None),
    (523.375, 28.582, 1.61548),  # 25
    (-2096.842, 1.0, None),
    (192.75, 40.981, 1.61548),
    (918.472, 2.7, None),
    (198.092, 27.472, 1.46393),
    (424.625, 5.627, None),  # 30
    (720.205, 20.495, 1.61548),
    (115.447, 32.914, None),
    (-432.333, 16.404, 1.61265),
    (225.0, 26.952, None),
    (-147.283, 17.48, 1.61265),  # 35
    (-1349.913, 43.313, None),
    (INF, 25.663, None),
    (-568.842, 31.885, 1.46393),
    (-206.204, 1.0, None),
    (1210.297, 32.85, 1.46393),  # 40
    (-360.352, 1.0, None),
    (403.19, 37.256, 1.61548),
    (-694.368, 10.901, None),
    (-352.861, 21.0, 1.61265),
    (-1232.232, 1.0, None),  # 45
    (372.482, 40.567, 1.46393),
    (-619.531, 1.0, None),
    (210.349, 31.297, 1.46393),
    (610.517, 1.0, None),
    (155.645, 34.48, 1.46393),  # 50
    (516.374, 7.004, None),
    (2022.223, 17.0, 1.61265),
    (111.072, 7.677, None),
    (140.438, 42.404, 1.46393),
    (INF, 10.415, None),  # 55
    (1005.087, 28.938, 1.47458),
    (104.792, 2.188, None),
    (76.55, 28.113, 1.46393),
    (1934.993, 25.189, None),  # 59
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6600550B1/embodiment-2")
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
