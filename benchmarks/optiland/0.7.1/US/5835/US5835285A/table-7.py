"""Lithography lens for 365 nm, NA 0.57, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 38
EPD = 1.0  # no value depends on it
DISTANCE = 83.70761  # of the object

ROWS = [  # radius, thickness, index
    (1185.708, 19.00074, 1.61298),  # 1
    (477.184, 6.60188, None),
    (1060.888, 30.01023, 1.61536),
    (-338.64042, 1.12825, None),
    (200.0, 32.71424, 1.61536),  # 5
    (-2276.779, 1.25667, None),
    (248.82758, 26.27974, 1.61536),
    (-1078.612, 3.19741, None),
    (-726.49629, 15.6, 1.61298),
    (110.53957, 25.83515, None),  # 10
    (2000.0, 19.48735, 1.48734),
    (-236.038, 3.28431, None),
    (-3000.0, 16.35209, 1.61536),
    (109.86653, 32.21675, None),
    (-153.78948, 12.94478, 1.61536),  # 15
    (226.94451, 35.22505, None),
    (-132.31662, 12.89677, 1.61536),
    (-830.43817, 15.0, None),
    (-330.52996, 22.58245, 1.61536),
    (-184.59786, 0.39125, None),  # 20
    (-1874.038, 28.55306, 1.61536),
    (-221.7357, 0.72991, None),
    (558.10318, 33.51075, 1.61536),
    (-552.83568, 0.96043, None),
    (478.84376, 25.74084, 1.48734),  # 25
    (-906.26315, 0.33363, None),
    (287.03514, 23.69782, 1.48734),
    (2359.179, 0.83738, None),
    (201.46068, 26.38775, 1.48734),
    (155.1971, 46.91024, None),  # 30
    (198.66962, 27.76454, 1.61536),
    (122.40099, 26.77778, None),
    (-220.19752, 13.01538, 1.61298),
    (3835.747, 12.87579, None),
    (-180.57897, 13.1502, 1.61298),  # 35
    (270.91501, 0.55149, None),
    (250.9265, 15.66663, 1.48734),
    (702.02997, 25.47244, None),
    (-1387.526, 15.362, 1.61298),
    (404.60733, 0.73901, None),  # 40
    (437.56855, 27.62162, 1.48734),
    (-242.82524, 0.51051, None),
    (476.89455, 34.23933, 1.48734),
    (-364.55546, 0.49298, None),
    (500.11721, 34.15684, 1.61536),  # 45
    (-381.64661, 9.55181, None),
    (-243.22857, 18.84686, 1.61298),
    (-378.77918, 0.50392, None),
    (355.95061, 30.00332, 1.61536),
    (6474.812, 0.49017, None),  # 50
    (171.50098, 30.27184, 1.48734),
    (722.00626, 0.48766, None),
    (113.44841, 38.20547, 1.48734),
    (442.8345, 3.61782, None),
    (730.67537, 19.05217, 1.61298),  # 55
    (73.59136, 17.1724, None),
    (78.92998, 30.61882, 1.48734),
    (-315.11137, 2.16189, None),
    (-286.11801, 26.15191, 1.61536),
    (-878.71576, 21.09296, None),  # 60
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835285A/table-7")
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
