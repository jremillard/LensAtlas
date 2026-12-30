"""Lithography lens for 248 nm, NA 0.48, example 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 28  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (785.237, 10.0, 1.50838),  # 1
    (226.496, 35.207, None),
    (338.103, 33.199, 1.50838),
    (-427.697, 0.1, None),
    (220.682, 32.878, 1.50838),  # 5
    (-1689.44, 0.1, None),
    (538.565, 16.636, 1.50838),
    (-2998.116, 42.31, None),
    (1798.948, 43.869, 1.50838),
    (86.594, 28.437, None),  # 10
    (-191.459, 10.0, 1.50838),
    (-365.426, 6.206, None),
    (205.426, 21.847, 1.50838),
    (-235.078, 0.1, None),
    (140.249, 29.042, 1.50838),  # 15
    (71.962, 23.223, None),
    (-103.352, 10.0, 1.50838),
    (291.836, 21.563, None),
    (-169.64, 13.859, 1.50838),
    (-146.345, 1.26, None),  # 20
    (548.483, 14.13, 1.50838),
    (-286.748, 0.1, None),
    (370.41, 17.795, 1.50838),
    (-192.733, 0.1, None),
    (289.711, 46.19, 1.50838),  # 25
    (98.118, 23.251, None),
    (-93.137, 27.168, 1.50838),
    (696.41, 35.1, None),
    (-2198.585, 41.2, 1.50838),
    (-183.512, 5.455, None),  # 30
    (960.84, 28.0, 1.50838),
    (-248.042, 0.1, None),
    (283.931, 29.471, 1.50838),
    (-582.356, 0.1, None),
    (149.928, 37.042, 1.50838),  # 35
    (467.49, 0.481, None),
    (97.951, 50.0, 1.50838),
    (62.066, 20.697, None),
    (8857.666, 10.0, 1.50838),
    (239.275, 0.1, None),  # 40
    (86.347, 11.242, 1.50838),
    (117.96, 0.1, None),
    (96.904, 19.741, 1.50838),
    (79.928, 1.583, None),
    (61.664, 14.024, 1.50838),  # 45
    (2778.127, 2.29, None),
    (-193.684, 9.0, 1.50838),
    (543.831, 12.42, None),  # 48
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5260832A/example-9")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
