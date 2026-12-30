"""Microscope objective for a close object, 14 elements, 3.71 mm, magnification 2, NA 0.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.19  # no value depends on it
DISTANCE = 2.0133  # of the object

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, 2.52174e-05, 0.0),
    3: (0.0, 8.68592e-05, 0.0),
    18: (0.0, -0.00025635, 0.0),
    19: (0.0, 0.000110244, 0.0),
    20: (0.0, -1.71924e-05, 0.0),
    21: (0.0, 4.70589e-05, 0.0),
    22: (0.0, -4.16768e-05, 0.0),
    27: (0.0, -0.00184423, -2.68348e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-7.0, 2.16, 1.53368),  # 1
    (-5.934, 0.1, None),
    (33.139, 2.32, 1.84666),
    (-9.292, 0.1, None),
    (-191.804, 1.74, 1.497),  # 5
    (-17.291, 2.0, None),
    (-5.386, 0.5, 1.60999),
    (-11.263, 0.0, 1001.0),
    (-11.262658, 0.2, 1.63762),
    (23.28, 0.72, None),  # 10
    (30.025, 2.34, 1.618),
    (-4.979, 0.7, 1.72047),
    (-10.584, 0.1, None),
    (INF, 1.07, None),
    (-11.693, 0.7, 1.72047),  # 15
    (12.173, 2.75, 1.618),
    (-10.862, 0.05, None),
    (10.882, 3.39, 1.497),
    (-11.666, 2.6, None),
    (8.928, 1.63, 1.58364),  # 20
    (6.663, 4.22, None),
    (12.13, 2.64, 1.6349),
    (-24.243, 2.64, None),
    (-50.39, 0.5, 1.53368),
    (5.177, 2.62, None),  # 25
    (-6.111, 0.5, 1.53368),
    (-7309.424, 1.1, None),
    (INF, 0.3, 1.5164),
    (INF, 0.3, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9151937B2/table-96")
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
radius, thickness, index = ROWS[23]
out["f_element14"] = focal_length(build([(radius, thickness, index), (ROWS[24][0], 0.0, None)], first=24))
print(json.dumps(out))
