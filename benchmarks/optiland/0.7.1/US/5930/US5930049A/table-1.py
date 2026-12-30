"""Lithography lens for 365 nm, NA 0.615, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 43
EPD = 1.0  # no value depends on it
DISTANCE = 85.84542  # of the object

ROWS = [  # radius, thickness, index
    (688.21752, 28.0, 1.615481),  # 1
    (-304.80855, 3.0, None),
    (-260.0, 16.0, 1.612652),
    (368.80413, 3.35615, None),
    (461.119, 29.7, 1.488581),  # 5
    (-307.69507, 0.5, None),
    (239.65577, 29.5, 1.615481),
    (-1376.88881, 0.5, None),
    (228.88522, 27.5, 1.615481),
    (INF, 1.0, None),  # 10
    (INF, 16.78114, 1.612652),
    (111.01247, 15.18344, None),
    (265.6833, 25.31033, 1.612652),
    (-454.57241, 0.5, None),
    (INF, 14.0, 1.615481),  # 15
    (118.40199, 22.46541, None),
    (-226.66098, 12.5, 1.488581),
    (194.3001, 41.51491, None),
    (-156.23447, 25.10411, 1.615481),
    (INF, 13.02696, None),  # 20
    (34928.96053, 32.95326, 1.615481),
    (-178.06192, 10.06888, None),
    (-131.67222, 37.89036, 1.615481),
    (-191.14704, 0.33328, None),
    (-469.70082, 24.5, 1.615481),  # 25
    (-283.99212, 0.5, None),
    (600.0, 27.2, 1.615481),
    (-765.79841, 1.0, None),
    (355.41259, 26.7, 1.615481),
    (-3341.54309, 0.5, None),  # 30
    (282.87225, 27.76907, 1.615481),
    (446.45715, 0.5, None),
    (202.70054, 32.51731, 1.615481),
    (200.68509, 8.5982, None),
    (343.84296, 16.0, 1.612652),  # 35
    (122.88028, 32.68047, None),
    (-238.49136, 12.0, 1.615481),
    (327.4283, 28.94742, None),
    (-128.99436, 25.18701, 1.612652),
    (-4297.59062, 0.74569, None),  # 40
    (-3796.93992, 35.83378, 1.488581),
    (-182.01599, 7.5, None),
    (INF, 10.0, None),
    (-1584.12678, 24.0, 1.488581),
    (-259.53358, 0.52257, None),  # 45
    (496.6696, 41.53348, 1.615481),
    (-312.30796, 5.38895, None),
    (-259.40216, 22.5, 1.612652),
    (-546.90264, 0.5, None),
    (419.50404, 22.8, 1.612652),  # 50
    (260.5114, 4.26113, None),
    (290.00312, 37.01218, 1.488581),
    (-1172.29742, 0.5, None),
    (224.50188, 28.3, 1.488581),
    (772.01014, 0.5, None),  # 55
    (160.97601, 28.2, 1.488581),
    (316.67288, 0.5, None),
    (142.78331, 42.24908, 1.488581),
    (1374.88582, 0.8, None),
    (1400.0, 21.59241, 1.612652),  # 60
    (80.50236, 23.59041, None),
    (86.82687, 65.03716, 1.615481),
    (723.24389, 19.0, None),  # 63
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5930049A/table-1")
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
