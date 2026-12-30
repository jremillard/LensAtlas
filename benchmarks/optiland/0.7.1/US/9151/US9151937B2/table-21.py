"""Microscope objective for a close object, 13 elements, 11.95 mm, magnification 1.33, NA 0.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.6  # no value depends on it
DISTANCE = 30.0007  # of the object

ASPHERES = {  # surface: K, A4
    1: (0.0, -2.9438e-05),
    2: (-32.935, 6.14622e-06),
    3: (0.0, -1.75346e-07),
    4: (0.0, -4.72517e-05),
    5: (-0.524, -1.41649e-05),
    8: (-7.887, 1.22953e-05),
    16: (-0.579, 2.95007e-05),
    17: (0.0, -2.68357e-05),
    18: (0.0, 6.31745e-05),
    19: (0.0, 0.000115528),
    20: (0.0, 6.62069e-06),
    21: (0.0, -5.81516e-05),
    22: (0.0, 0.000113853),
    23: (0.0, -0.000170151),
    24: (0.0, -0.000346508),
    25: (0.0, -8.40323e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (37.191, 2.51, 1.84666),  # 1
    (-60.365, 0.1, None),
    (45.462, 0.7, 1.58364),
    (17.208, 0.1, None),
    (14.316, 4.65, 1.497),  # 5
    (-53.76, 0.1, None),
    (23.156, 3.55, 1.497),
    (-23.67, 0.1, None),
    (22.799, 2.41, 1.618),
    (-29.442, 0.7, 1.72047),  # 10
    (7.65, 1.45, None),
    (INF, 1.07, None),
    (-25.486, 0.7, 1.72047),
    (7.699, 2.32, 1.618),
    (50.679, 0.1, None),  # 15
    (12.228, 2.01, 1.497),
    (98.73, 16.81, None),
    (31.846, 6.3, 1.497),
    (-77.563, 2.03, None),
    (14.198, 3.25, 1.6349),  # 20
    (201.898, 4.35, None),
    (-12.028, 0.7, 1.53368),
    (20.065, 1.37, None),
    (34.84, 0.7, 1.53368),
    (16.829, 1.23, None),  # 25
    (INF, 0.38, 1.5164),
    (INF, 0.3, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9151937B2/table-21")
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
