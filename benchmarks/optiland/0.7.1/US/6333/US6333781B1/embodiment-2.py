"""Lithography lens for 248 nm, NA 0.65, 1/5, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 46
EPD = 1.0  # no value depends on it
DISTANCE = 86.551  # of the object

ROWS = [  # radius, thickness, index
    (2589.405, 20.0, 1.50839),  # 1
    (-570.803, 4.586, None),
    (-448.305, 17.5, 1.50839),
    (327.304, 6.322, None),
    (484.159, 34.264, 1.50839),  # 5
    (-337.77, 1.0, None),
    (222.215, 34.773, 1.50839),
    (-2310.615, 1.0, None),
    (256.513, 23.402, 1.50839),
    (1038.413, 1.0, None),  # 10
    (246.864, 21.364, 1.50839),
    (108.069, 25.409, None),
    (536.405, 24.189, 1.50839),
    (-326.65, 1.0, None),
    (INF, 14.0, 1.50839),  # 15
    (132.563, 25.824, None),
    (-192.521, 14.0, 1.50839),
    (244.83, 23.592, None),
    (-137.386, 14.0, 1.50839),
    (INF, 25.658, None),  # 20
    (INF, 37.025, 1.50839),
    (-173.321, 12.535, None),
    (-129.655, 35.186, 1.50839),
    (-191.719, 1.0, None),
    (-717.342, 25.908, 1.50839),  # 25
    (-279.181, 1.0, None),
    (6187.075, 25.692, 1.50839),
    (-466.07, 1.0, None),
    (582.666, 24.582, 1.50839),
    (-1567.926, 1.0, None),  # 30
    (211.511, 32.42, 1.50839),
    (727.206, 1.0, None),
    (205.926, 34.5, 1.50839),
    (138.35, 10.782, None),
    (188.301, 20.142, 1.50839),  # 35
    (132.729, 36.26, None),
    (-225.973, 15.0, 1.50839),
    (258.427, 33.289, None),
    (-147.108, 21.204, 1.50839),
    (-2917.948, 11.975, None),  # 40
    (-357.473, 25.236, 1.50839),
    (-223.201, 7.038, None),
    (INF, 8.26, None),
    (2119.485, 37.246, 1.50839),
    (-251.127, 0.0, None),  # 45
    (INF, 9.042, None),
    (473.778, 35.983, 1.50839),
    (-712.648, 22.514, None),
    (-248.337, 29.919, 1.50839),
    (-308.957, 1.0, None),  # 50
    (954.824, 30.124, 1.50839),
    (-777.965, 1.0, None),
    (269.898, 32.812, 1.50839),
    (971.838, 1.0, None),
    (184.725, 34.605, 1.50839),  # 55
    (422.567, 1.0, None),
    (140.115, 38.657, 1.50839),
    (385.984, 5.754, None),
    (667.269, 26.967, 1.50839),
    (81.075, 26.49, None),  # 60
    (84.983, 56.917, 1.50839),
    (526.743, 17.504, None),  # 62
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6333781B1/embodiment-2")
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
