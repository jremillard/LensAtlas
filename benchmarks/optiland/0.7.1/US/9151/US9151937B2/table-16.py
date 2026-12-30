"""Microscope objective for a close object, 10 elements, 10.48 mm, magnification 1.05, NA 0.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.52  # no value depends on it
DISTANCE = 16.9828  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 9.48776e-05, 0.0),
    2: (0.0, 0.000131636, 0.0),
    6: (0.0, 4.63529e-05, 0.0),
    14: (-0.579, -8.09511e-05, 0.0),
    15: (0.0, 1.88059e-05, 0.0),
    16: (0.0, -7.81147e-05, 0.0),
    17: (0.0, -1.26355e-05, 0.0),
    18: (0.0, 0.00027508, 0.0),
    19: (0.0, -0.000402076, 6.67549e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (44.49, 2.9, 1.84666),  # 1
    (1042.481, 0.1, None),
    (32.397, 3.52, 1.497),
    (-23.206, 0.1, None),
    (14.648, 3.55, 1.497),  # 5
    (-33.42, 0.1, None),
    (11.152, 3.61, 1.618),
    (-8.805, 0.7, 1.72047),
    (5.456, 0.96, None),
    (INF, 0.72, None),  # 10
    (-9.368, 0.7, 1.90366),
    (58.101, 4.03, 1.618),
    (-11.863, 1.16, None),
    (22.578, 4.5, 1.497),
    (-10.017, 1.59, None),  # 15
    (33.644, 3.89, 1.58364),
    (-23.118, 5.88, None),
    (-8.96, 0.7, 1.53368),
    (13.998, 3.7, None),
    (INF, 0.3, 1.5164),  # 20
    (INF, 0.31, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9151937B2/table-16")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[7]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[11]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[15]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
radius, thickness, index = ROWS[17]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[18][0], 0.0, None)], first=18))
print(json.dumps(out))
