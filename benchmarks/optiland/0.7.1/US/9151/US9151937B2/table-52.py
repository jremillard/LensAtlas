"""Microscope objective for a close object, 12 elements, 15.3 mm, magnification 1.4, NA 0.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.76  # no value depends on it
DISTANCE = 31.8005  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 6.61716e-05, 0.0),
    2: (0.0, 5.97222e-05, 0.0),
    5: (-0.834, -2.83924e-06, 0.0),
    8: (0.0, 0.000105701, 0.0),
    16: (-0.579, -6.90189e-05, 0.0),
    17: (0.0, -5.47808e-05, 0.0),
    18: (0.0, -0.000486035, 0.0),
    19: (0.0, -0.000542665, 0.0),
    20: (0.0, -0.000304526, 0.0),
    21: (0.0, 2.66622e-05, 0.0),
    22: (0.0, -0.000209838, 0.0),
    23: (0.0, -0.000685269, -2.12762e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (51.478, 3.2, 1.84666),  # 1
    (-38.56, 2.65, None),
    (-19.565, 3.38, 1.65412),
    (30.186, 0.21, None),
    (19.873, 4.5, 1.497),  # 5
    (-18.633, 0.1, None),
    (10.628, 4.21, 1.497),
    (212.692, 0.1, None),
    (24.897, 3.19, 1.618),
    (-30.693, 0.7, 1.72047),  # 10
    (12.401, 0.9, None),
    (INF, 0.1, None),
    (55.667, 0.7, 1.90366),
    (7.805, 1.84, 1.618),
    (10.579, 0.3, None),  # 15
    (6.428, 4.02, 1.497),
    (-23.103, 1.57, None),
    (-110.48, 0.7, 1.497),
    (6.147, 6.35, None),
    (17.957, 3.44, 1.58364),  # 20
    (-9.569, 2.94, None),
    (-11.357, 0.7, 1.53368),
    (14.587, 11.7, None),
    (INF, 0.38, 1.5164),
    (INF, 0.3, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9151937B2/table-52")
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
print(json.dumps(out))
