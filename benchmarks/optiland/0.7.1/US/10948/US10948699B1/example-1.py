"""Projection lens, 31 elements, 11.32 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 49
EPD = 0.57  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 9.00256855959e-06, -3.65462193146e-09, 1.75319534256e-12, -4.94267294884e-16),
    4: (0.0, 7.96956447275e-06, 2.03323254043e-09, -8.74265305975e-13, -2.95018575103e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (147.7946, 10.7403, 1.72916),  # 1
    (44.7071, 4.8034, None),
    (133.3356, 5.8435, 1.58573),
    (38.1485, 34.1834, None),
    (132.4823, 30.0007, 1.8061),  # 5
    (-135.1744, 5.9796, None),
    (-138.6883, 29.9992, 1.84666),
    (225.186, 6.757, None),
    (-80.4586, 14.9991, 1.7725),
    (-37.9774, 0.2001, None),  # 10
    (323.9486, 12.6694, 1.7725),
    (-111.0361, 73.0244, None),
    (104.3289, 24.9992, 1.804),
    (-473.5056, 34.186, None),
    (-68.6404, 25.0007, 1.51742),  # 15
    (104.6105, 6.2112, None),
    (216.2068, 16.0801, 1.804),
    (-143.5173, 50.0335, None),
    (286.282, 12.3016, 1.72916),
    (-181.1906, 101.9231, None),  # 20
    (166.2958, 10.1691, 1.497),
    (-99.788, 0.1991, None),
    (70.099, 15.3975, 1.60311),
    (-69.6824, 0.378, None),
    (-66.9256, 1.8005, 1.74),  # 25
    (48.6288, 24.106, None),
    (-33.5706, 1.7991, 1.68893),
    (-43.7213, 0.1991, None),
    (178.0573, 16.5633, 1.59522),
    (-100.478, 69.2758, None),  # 30
    (101.4829, 19.279, 1.801),
    (-1641.9796, 0.1996, None),
    (45.9542, 16.0916, 1.8061),
    (61.4489, 19.9997, None),
    (409.0962, 8.1298, 1.80518),  # 35
    (48.2416, 10.9665, None),
    (-192.0879, 1.7991, 1.80518),
    (82.2784, 19.9195, None),
    (-32.3837, 2.9422, 1.60562),
    (-235.4556, 5.0655, None),  # 40
    (-94.9332, 17.8968, 1.80518),
    (-48.7815, 0.2006, None),
    (513.9702, 20.674, 1.7725),
    (-85.3754, 0.2, None),
    (53.1373, 20.0005, 1.804),  # 45
    (1986.4668, 1.2195, None),
    (-1350.6512, 25.0009, 1.6727),
    (25.1241, 28.4952, None),
    (INF, 2.3266, None),
    (-34.6262, 8.1495, 1.84666),  # 50
    (96.9027, 0.1006, None),
    (89.2564, 9.153, 1.497),
    (-40.9579, 2.1969, None),
    (64.9451, 22.9578, 1.497),
    (-70.8361, 0.2008, None),  # 55
    (127.6592, 13.1233, 1.497),
    (-47.1138, 0.6331, None),
    (-44.7589, 2.262, 1.7495),
    (79.6891, 4.3197, None),
    (662.8004, 8.2456, 1.497),  # 60
    (-88.5837, 6.1239, None),
    (160.3263, 12.3154, 1.89286),
    (-111.9534, 34.0, None),
    (INF, 61.838, 1.51633),
    (INF, 3.9696, None),  # 65
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10948699B1/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
