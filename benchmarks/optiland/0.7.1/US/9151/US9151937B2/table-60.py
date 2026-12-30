"""Microscope objective for a close object, 13 elements, 10.62 mm, magnification 1.33, NA 0.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.53  # no value depends on it
DISTANCE = 29.7847  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 9.77276e-06, 0.0),
    2: (0.0, 1.67764e-05, 0.0),
    5: (-0.659, 1.08105e-05, 0.0),
    18: (-0.579, 5.63637e-06, 5.19107e-07),
    19: (0.0, 2.26706e-06, 6.14099e-07),
    20: (0.0, -3.93066e-06, 0.0),
    21: (0.0, 1.90962e-06, 0.0),
    22: (0.0, -3.81502e-05, 0.0),
    23: (0.0, 2.47354e-06, 0.0),
    24: (0.0, 7.91457e-06, 1.44833e-06),
    25: (0.0, -1.11135e-05, -2.19459e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (30.853, 3.59, 1.84666),  # 1
    (-228.348, 0.3, None),
    (34.422, 0.7, 1.62588),
    (14.782, 0.3, None),
    (12.104, 6.41, 1.497),  # 5
    (-35.889, 0.3, None),
    (-49.464, 0.2, 1.63762),
    (-49.078, 0.0, 1001.0),
    (-49.077189, 0.7, 1.60999),
    (-60.906, 0.3, None),  # 10
    (16.056, 4.14, 1.618),
    (-51.065, 0.7, 1.72047),
    (11.329, 1.5, None),
    (INF, -0.25, None),
    (29.773, 0.7, 1.90366),  # 15
    (8.337, 3.21, 1.618),
    (36.482, 1.31, None),
    (10.0, 3.43, 1.497),
    (108.943, 5.3, None),
    (-760.614, 0.7, 1.497),  # 20
    (12.153, 8.57, None),
    (10.932, 4.26, 1.58364),
    (-46.469, 4.54, None),
    (-10.332, 0.75, 1.53368),
    (15.919, 2.85, None),  # 25
    (INF, 0.38, 1.5164),
    (INF, 0.3, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9151937B2/table-60")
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
radius, thickness, index = ROWS[8]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[11]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[14]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[15]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
radius, thickness, index = ROWS[17]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[18][0], 0.0, None)], first=18))
radius, thickness, index = ROWS[19]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[20][0], 0.0, None)], first=20))
radius, thickness, index = ROWS[21]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[22][0], 0.0, None)], first=22))
print(json.dumps(out))
