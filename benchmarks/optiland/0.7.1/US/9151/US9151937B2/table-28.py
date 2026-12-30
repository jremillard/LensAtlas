"""Microscope objective for a close object, 12 elements, 5.39 mm, magnification 1.6, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.27  # no value depends on it
DISTANCE = 16.0173  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 4.45476e-05, 0.0),
    2: (0.0, 4.21609e-05, 0.0),
    3: (1.63, -6.68631e-05, 0.0),
    6: (0.0, 0.000102748, 0.0),
    14: (-0.579, -5.95923e-05, 0.0),
    15: (0.0, -0.000192311, 0.0),
    16: (0.0, -0.000260712, 0.0),
    17: (0.0, 3.61925e-09, 0.0),
    18: (0.0, 6.14546e-07, 0.0),
    19: (0.0, 8.97691e-05, 0.0),
    20: (0.0, 7.96105e-11, 0.0),
    21: (0.0, 1.79636e-10, 0.0),
    22: (0.0, 2.08521e-10, 0.0),
    23: (0.0, -0.000736017, 1.85128e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (26.126, 2.52, 1.84666),  # 1
    (156.726, 0.44, None),
    (19.398, 3.22, 1.497),
    (668.362, 0.1, None),
    (22.441, 4.29, 1.497),  # 5
    (-18.521, 0.1, None),
    (-32.011, 3.31, 1.618),
    (-10.629, 0.7, 1.72047),
    (-32.981, -0.18, None),
    (INF, 0.91, None),  # 10
    (-54.468, 0.7, 1.90366),
    (10.084, 3.88, 1.618),
    (-38.832, 5.09, None),
    (11.83, 4.5, 1.497),
    (32.748, 6.33, None),  # 15
    (-51.536, 0.7, 1.497),
    (-5076.695, 1.5, None),
    (16.498, 4.5, 1.58364),
    (-18.479, 2.95, None),
    (-13.897, 0.7, 1.497),  # 20
    (14.288, 2.43, None),
    (-9.91, 0.5, 1.53368),
    (19.02, 1.2, None),
    (INF, 0.3, 1.5164),
    (INF, 0.31, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9151937B2/table-28")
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
radius, thickness, index = ROWS[19]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[20][0], 0.0, None)], first=20))
radius, thickness, index = ROWS[21]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[22][0], 0.0, None)], first=22))
print(json.dumps(out))
