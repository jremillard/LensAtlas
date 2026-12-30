"""Microscope objective for a close object, 11 elements, 5.34 mm, magnification 3.56, NA 0.6. Optiland 0.7.1.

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
DISTANCE = 0.8776  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-6.559, -0.00307798, 0.000719063, -0.000143633, 0.0),
    2: (8.617, -0.00124859, 1.39145e-05, -4.33338e-07, 0.0),
    3: (-1.217, 2.14714e-05, 4.97776e-07, 6.93013e-09, 0.0),
    4: (-5.042, 7.67295e-05, 3.42831e-06, -3.37151e-08, 0.0),
    5: (-2.297, -6.04721e-05, -3.09153e-06, 4.84282e-08, 0.0),
    6: (3.319, -8.28348e-05, -6.61324e-07, 3.2462e-08, 0.0),
    14: (-2.342, -9.16209e-05, 8.36992e-07, -4.4506e-09, 0.0),
    15: (-0.501, -1.6222e-05, -5.10344e-07, -3.96678e-09, 0.0),
    16: (-0.081, -0.00017472, 6.86575e-06, -9.76272e-08, 0.0),
    17: (-1.09, 0.000145428, -1.07366e-06, -5.76918e-09, 0.0),
    18: (-35.703, 0.000212538, -2.80559e-06, -1.821e-08, -2.49815e-12),
    19: (-1.24, -0.000124964, -2.05558e-07, -4.46527e-09, -7.30148e-11),
    20: (-4.876, -0.000870533, 5.71807e-06, 5.33843e-08, -2.87801e-10),
    21: (-1.928, -0.000356431, 1.04471e-05, -2.60887e-07, 3.89803e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-8.599, 5.93, 1.53368),  # 1
    (-19.84, 0.05, None),
    (17.84, 5.28, 1.6349),
    (-14.375, 0.06, None),
    (7.961, 3.54, 1.497),  # 5
    (-22.188, 0.05, None),
    (52.926, 2.61, 1.618),
    (-8.538, 0.5, 1.72047),
    (11.099, 0.96, None),
    (INF, 0.66, None),  # 10
    (-15.771, 0.5, 1.72047),
    (10.927, 2.65, 1.618),
    (-21.93, 0.05, None),
    (12.592, 4.04, 1.497),
    (-13.902, 15.89, None),  # 15
    (-7.47, 7.77, 1.58364),
    (-6.239, 3.85, None),
    (-13.303, 2.4, 1.6349),
    (-20.86, 0.3, None),
    (6.006, 4.42, 1.53368),  # 20
    (2.794, 5.0, None),
    (INF, 0.3, 1.5164),
    (INF, 0.53, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9151937B2/table-64")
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
print(json.dumps(out))
