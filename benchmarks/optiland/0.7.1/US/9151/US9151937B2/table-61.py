"""Microscope objective for a close object, 13 elements, 8.96 mm, magnification 3.57, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.45  # no value depends on it
DISTANCE = 1.5437  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.58, -0.000912075, 5.36263e-05, -3.61636e-06, 0.0),
    2: (0.348, -0.000671325, 4.96564e-06, -1.02244e-07, 0.0),
    3: (-0.448, 2.69179e-05, 2.59561e-07, 1.81093e-09, 0.0),
    4: (-2.729, 2.62358e-05, 1.66698e-06, -5.24204e-09, 0.0),
    5: (-2409.52, -5.88015e-06, -5.65544e-08, 0.0, 0.0),
    6: (0.023, 8.78714e-06, 4.93409e-09, 0.0, 0.0),
    7: (-2.423, -3.77237e-05, -3.90286e-07, 6.14283e-09, 0.0),
    8: (1.443, -3.05033e-05, 1.086e-07, 1.41866e-09, 0.0),
    16: (-1.658, -1.51099e-05, 1.28932e-07, -7.26513e-10, 0.0),
    17: (0.184, -2.4395e-05, -7.20933e-08, 4.75546e-10, 0.0),
    18: (0.132, 6.92244e-06, 6.19572e-07, 8.38466e-09, 0.0),
    19: (-2.887, 8.20744e-06, -4.23855e-07, 2.8003e-09, 0.0),
    20: (-0.631, -4.16331e-06, -1.26465e-07, -9.14719e-09, 0.0),
    21: (-1.191, 5.22955e-05, -4.06789e-07, -1.05876e-09, 0.0),
    22: (-31.151, 7.85252e-05, -4.81367e-07, -3.45006e-09, 2.89579e-12),
    23: (-0.713, -4.71492e-05, -4.75038e-08, -1.74975e-10, -7.9736e-12),
    24: (-4.264, -0.000318002, 1.39934e-06, 7.25578e-09, -5.39754e-11),
    25: (-1.881, -0.000356331, 5.70132e-06, -5.32334e-08, 2.10863e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-8.586, 6.54, 1.53368),  # 1
    (-38.013, 0.08, None),
    (23.658, 5.62, 1.6349),
    (-13.749, 0.05, None),
    (483.93, 0.5, 1.58364),  # 5
    (31.754, 0.05, None),
    (10.006, 6.19, 1.497),
    (-22.587, 0.05, None),
    (36.901, 4.56, 1.618),
    (-9.647, 0.5, 1.72047),  # 10
    (15.812, 1.63, None),
    (INF, 0.83, None),
    (-23.387, 0.5, 1.72047),
    (18.752, 3.04, 1.618),
    (-24.584, 0.12, None),  # 15
    (13.844, 5.92, 1.497),
    (-20.251, 9.46, None),
    (-10.122, 5.91, 1.58364),
    (-13.868, 2.45, None),
    (-9.722, 7.6, 1.58364),  # 20
    (-7.658, 3.02, None),
    (-16.164, 3.7, 1.6349),
    (-27.524, 0.05, None),
    (7.572, 5.94, 1.53368),
    (3.912, 6.0, None),  # 25
    (INF, 0.3, 1.5164),
    (INF, 6.28, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9151937B2/table-61")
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
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[9]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[13]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[15]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
radius, thickness, index = ROWS[17]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[18][0], 0.0, None)], first=18))
radius, thickness, index = ROWS[19]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[20][0], 0.0, None)], first=20))
radius, thickness, index = ROWS[21]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[22][0], 0.0, None)], first=22))
radius, thickness, index = ROWS[23]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[24][0], 0.0, None)], first=24))
print(json.dumps(out))
