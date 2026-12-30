"""Lithography lens for 365 nm, NA 0.57, embodiment 3. Optiland 0.7.1.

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
DISTANCE = 105.97406  # of the object

ROWS = [  # radius, thickness, index
    (835.9345, 19.00074, 1.61298),  # 1
    (349.00002, 6.60188, None),
    (493.73823, 30.01023, 1.61536),
    (-364.99999, 1.12825, None),
    (189.67357, 32.71424, 1.61536),  # 5
    (INF, 1.25667, None),
    (219.68925, 26.27974, 1.61536),
    (-2935.5, 2.86486, None),
    (-1456.03, 15.6, 1.61298),
    (98.87901, 25.83515, None),  # 10
    (572.77742, 19.48735, 1.48734),
    (-245.99492, 3.28431, None),
    (-517.01308, 16.35209, 1.61536),
    (118.78195, 22.95916, None),
    (-151.83256, 12.94478, 1.61536),  # 15
    (196.86505, 33.7471, None),
    (-129.2578, 12.89677, 1.61536),
    (-491.95895, 13.46314, None),
    (-246.12435, 22.58245, 1.61536),
    (-166.51997, 0.39125, None),  # 20
    (-1477.305, 28.55306, 1.61536),
    (-216.04701, 0.72991, None),
    (425.36937, 33.51075, 1.61536),
    (-524.95999, 0.96043, None),
    (438.35798, 25.74084, 1.48734),  # 25
    (-1678.66, 0.33363, None),
    (292.51673, 23.69782, 1.48734),
    (1518.72, 0.83738, None),
    (218.42396, 26.38775, 1.48734),
    (148.35403, 33.09868, None),  # 30
    (203.95726, 27.76454, 1.61536),
    (133.43801, 30.671, None),
    (-211.86216, 13.01538, 1.61298),
    (-1024.57, 15.5369, None),
    (-160.75584, 13.1502, 1.61298),  # 35
    (270.91502, 0.55149, None),
    (250.9265, 15.66663, 1.48734),
    (702.02996, 23.07586, None),
    (-827.25951, 15.362, 1.61298),
    (2298.0, 0.73901, None),  # 40
    (2301.62, 27.62162, 1.48734),
    (-223.08205, 0.51051, None),
    (488.6744, 34.23933, 1.48734),
    (-319.00802, 0.49298, None),
    (500.98379, 34.15684, 1.61536),  # 45
    (-369.12909, 9.55181, None),
    (-242.59289, 18.84686, 1.61298),
    (-613.52998, 0.50392, None),
    (347.10206, 30.00332, 1.61536),
    (-1728.4, 0.49017, None),  # 50
    (180.81644, 30.27184, 1.48734),
    (728.32004, 0.48766, None),
    (119.02258, 38.20547, 1.48734),
    (609.84003, 3.61782, None),
    (1650.31, 19.05217, 1.61298),  # 55
    (77.86795, 17.1724, None),
    (81.07073, 30.61882, 1.48734),
    (-335.26499, 2.16189, None),
    (-316.9629, 26.15191, 1.61536),
    (-848.55009, 21.09296, None),  # 60
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835285A/table-5")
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
