"""Microscope objective for a close object, 11 elements, 11.19 mm, magnification 1.3, NA 0.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.56  # no value depends on it
DISTANCE = 16.5894  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 7.72147e-06, -1.56655e-07),
    2: (0.0, 4.95212e-06, 0.0),
    3: (0.0, 7.5199e-06, 0.0),
    4: (-0.28, -4.12102e-05, 0.0),
    7: (0.0, 9.26104e-05, 0.0),
    15: (-0.579, -1.80982e-05, 0.0),
    16: (0.0, 6.97386e-05, 0.0),
    17: (0.0, -8.07041e-05, 0.0),
    18: (0.0, -0.000142087, 0.0),
    19: (0.0, 0.000127864, 0.0),
    20: (0.0, -0.000123475, -7.64122e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.98, 5.56, 1.497),  # 1
    (-20.0, 0.9, 1.51633),
    (13.407, 1.32, None),
    (13.448, 4.59, 1.497),
    (-23.931, 0.1, None),  # 5
    (20.404, 3.02, 1.497),
    (-54.118, 0.3, None),
    (15.79, 4.48, 1.618),
    (-19.586, 0.7, 1.72047),
    (16.357, 0.91, None),  # 10
    (INF, 0.94, None),
    (14.986, 4.5, 1.755),
    (-30.0, 1.15, 1.62588),
    (5.558, 3.03, None),
    (-7.759, 4.5, 1.497),  # 15
    (-9.446, 0.3, None),
    (14.699, 4.5, 1.8061),
    (-33.41, 2.7, None),
    (-12.364, 2.02, 1.53368),
    (20.278, 1.43, None),  # 20
    (INF, 0.38, 1.5164),
    (INF, 0.31, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9151937B2/table-40")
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
radius, thickness, index = ROWS[1]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[8]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[11]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[12]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[14]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[16]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[17][0], 0.0, None)], first=17))
radius, thickness, index = ROWS[18]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[19][0], 0.0, None)], first=19))
print(json.dumps(out))
