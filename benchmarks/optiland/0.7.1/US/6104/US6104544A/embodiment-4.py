"""Lithography lens for 248 nm, NA 0.55, 1/5, embodiment 4. Optiland 0.7.1.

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
DISTANCE = 104.71662  # of the object

ROWS = [  # radius, thickness, index
    (955.26796, 23.0, 1.50839),  # 1
    (-675.53148, 20.81278, None),
    (788.04209, 24.0, 1.50839),
    (-320.7787, 7.92536, None),
    (-261.99847, 20.0, 1.50839),  # 5
    (-613.40707, 1.0475, None),
    (343.77433, 27.0, 1.50839),
    (-614.74297, 0.97572, None),
    (220.40014, 24.0, 1.50839),
    (111.87626, 27.04713, None),  # 10
    (230.0, 23.0, 1.50839),
    (-410.0, 1.10686, None),
    (-2449.05, 17.0, 1.50839),
    (118.87129, 18.767, None),
    (-632.77988, 12.9, 1.50839),  # 15
    (143.15226, 26.88549, None),
    (-108.88557, 15.0, 1.50839),
    (595.224, 52.22565, None),
    (1526.21, 35.0, 1.50839),
    (-168.52598, 14.91509, None),  # 20
    (-120.87196, 22.8, 1.50839),
    (-188.10351, 2.79782, None),
    (-3191.22, 27.0, 1.50839),
    (-296.62706, 2.87255, None),
    (697.45117, 28.0, 1.50839),  # 25
    (-669.27158, 2.4978, None),
    (358.82454, 27.0, 1.50839),
    (-2986.21, 1.64701, None),
    (223.50971, 31.0, 1.50839),
    (-1510.16, 8.60527, None),  # 30
    (-3596.81, 21.0, 1.50839),
    (141.11696, 9.7689, None),
    (194.353, 17.0, 1.50839),
    (157.66411, 31.54706, None),
    (-209.96142, 15.9, 1.50839),  # 35
    (307.10883, 42.27, None),
    (INF, 14.41624, None),
    (-175.13115, 18.0, 1.50839),
    (-1162.95, 6.28784, None),
    (-505.38166, 23.0, 1.50839),  # 40
    (-213.39177, 1.14438, None),
    (3114.45, 23.0, 1.50839),
    (-339.03822, 2.92283, None),
    (460.54759, 40.0, 1.50839),
    (-326.27369, 9.43498, None),  # 45
    (-231.89968, 27.0, 1.50839),
    (-372.57441, 1.10071, None),
    (390.03678, 28.0, 1.50839),
    (-1994.66, 4.83032, None),
    (182.18377, 29.0, 1.50839),  # 50
    (525.45378, 3.29194, None),
    (138.6773, 39.9, 1.50839),
    (312.43609, 9.82671, None),
    (511.48346, 23.0, 1.50839),
    (81.45867, 7.04896, None),  # 55
    (93.64185, 34.0, 1.50839),
    (934.3456, 2.0, None),
    (826.70065, 35.0, 1.50839),
    (1680.21, 28.7632, None),  # 59
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6104544A/embodiment-4")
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
