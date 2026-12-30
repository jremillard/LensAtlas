"""Lithography lens for 365 nm, NA 0.52, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 108.671  # of the object

ROWS = [  # radius, thickness, index
    (2014.189, 18.0, 1.61265),  # 1
    (296.824, 5.634, None),
    (317.104, 37.032, 1.46393),
    (-628.56, 1.0, None),
    (484.71, 28.619, 1.61548),  # 5
    (-998.956, 1.0, None),
    (283.13, 29.908, 1.61548),
    (7410.218, 1.0, None),
    (233.039, 22.251, 1.61265),
    (136.798, 20.152, None),  # 10
    (393.096, 24.589, 1.61548),
    (-774.973, 1.0, None),
    (5200.0, 15.0, 1.46393),
    (129.927, 23.576, None),
    (-729.461, 15.068, 1.46393),  # 15
    (194.388, 36.002, None),
    (-219.245, 15.371, 1.46393),
    (385.617, 30.884, None),
    (-123.476, 15.0, 1.61265),
    (-2462.517, 4.749, None),  # 20
    (72079.272, 44.358, 1.46393),
    (-164.365, 1.04, None),
    (-430.639, 26.909, 1.61548),
    (-227.56, 1.0, None),
    (-107138.971, 28.305, 1.61548),  # 25
    (-417.327, 1.0, None),
    (318.244, 36.396, 1.61548),
    (-5130.548, 1.252, None),
    (217.233, 34.322, 1.61548),
    (800.147, 1.027, None),  # 30
    (198.579, 25.327, 1.46393),
    (365.795, 5.187, None),
    (495.017, 16.558, 1.61548),
    (123.56, 31.738, None),
    (-408.905, 15.466, 1.61265),  # 35
    (223.379, 29.466, None),
    (-144.209, 15.023, 1.61265),
    (-1282.715, 45.782, None),
    (INF, 23.833, None),
    (-648.777, 28.616, 1.46393),  # 40
    (-213.845, 1.095, None),
    (1004.569, 37.827, 1.46393),
    (-306.465, 2.196, None),
    (546.948, 30.975, 1.61548),
    (-836.559, 13.854, None),  # 45
    (-331.552, 18.523, 1.61265),
    (-640.3, 1.0, None),
    (253.111, 41.066, 1.46393),
    (-3935.806, 1.0, None),
    (231.463, 26.916, 1.46393),  # 50
    (463.993, 12.973, None),
    (157.799, 34.93, 1.46393),
    (616.457, 5.379, None),
    (1269.284, 15.127, 1.61265),
    (100.172, 13.803, None),  # 55
    (104.074, 37.36, 1.46393),
    (INF, 16.576, None),
    (704.105, 15.29, 1.46393),
    (129.344, 5.677, None),
    (85.802, 26.186, 1.46393),  # 60
    (359.698, 25.136, None),  # 61
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6600550B1/embodiment-3")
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
