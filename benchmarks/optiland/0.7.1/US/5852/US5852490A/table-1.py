"""Lithography lens for 365 nm, NA 0.62, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 45
EPD = 1.0  # no value depends on it
DISTANCE = 89.65  # of the object

ROWS = [  # radius, thickness, index
    (INF, 24.0, 1.61548),  # 1
    (-531.881, 0.5, None),
    (1104.059, 18.0, 1.61265),
    (255.431, 5.483, None),
    (327.711, 35.384, 1.48858),  # 5
    (-359.443, 0.5, None),
    (185.781, 30.655, 1.61548),
    (1322.182, 1.132, None),
    (168.786, 20.0, 1.61265),
    (119.569, 21.502, None),  # 10
    (1072.143, 19.611, 1.48858),
    (-360.0, 0.538, None),
    (INF, 11.778, 1.61548),
    (109.248, 22.806, None),
    (-326.667, 19.026, 1.61548),  # 15
    (265.643, 29.341, None),
    (-173.435, 16.906, 1.61548),
    (INF, 1.476, None),
    (INF, 28.0, 1.61265),
    (-222.691, 35.745, None),  # 20
    (-111.227, 20.0, 1.61265),
    (-192.996, 0.633, None),
    (-279.097, 29.0, 1.61548),
    (-161.834, 0.5, None),
    (-1975.662, 28.206, 1.61548),  # 25
    (-309.687, 0.5, None),
    (440.594, 30.177, 1.61548),
    (-880.644, 0.5, None),
    (238.555, 28.012, 1.61548),
    (767.881, 0.55, None),  # 30
    (194.345, 25.0, 1.48858),
    (276.46, 4.315, None),
    (347.485, 15.0, 1.61265),
    (279.555, 6.194, None),
    (431.474, 15.091, 1.61548),  # 35
    (115.261, 32.234, None),
    (-206.306, 11.776, 1.61265),
    (243.147, 29.754, None),
    (-120.027, 42.742, 1.61265),
    (INF, 1.0, None),  # 40
    (1483.642, 42.88, 1.48858),
    (-179.843, 1.416, None),
    (-2788.744, 30.003, 1.48858),
    (-265.715, 0.846, None),
    (INF, 8.0, None),  # 45
    (380.423, 36.2, 1.61548),
    (-486.693, 9.223, None),
    (-297.922, 20.0, 1.61265),
    (-543.66, 5.0, None),
    (322.369, 20.0, 1.61265),  # 50
    (202.379, 15.117, None),
    (357.384, 33.0, 1.61548),
    (-2968.481, 0.5, None),
    (199.918, 33.785, 1.48858),
    (772.323, 0.5, None),  # 55
    (159.448, 35.451, 1.48858),
    (254.318, 0.5, None),
    (129.479, 42.998, 1.48858),
    (4229.259, 0.5, None),
    (1082.306, 15.0, 1.61265),  # 60
    (74.634, 28.943, None),
    (78.815, 28.615, 1.61548),
    (3000.0, 2.102, None),
    (INF, 15.007, 1.61265),
    (820.248, 21.34773, None),  # 65
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5852490A/table-1")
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
