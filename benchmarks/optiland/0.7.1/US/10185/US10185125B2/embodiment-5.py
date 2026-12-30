"""Miniature camera lens, 5 elements, 3.17 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.77244, -0.051489, 0.12149, -0.38733, 0.48395, -0.31269, 0.0058382, 0.0),
    2: (-0.47933, 0.0098867, -0.15305, 0.48228, -1.0802, 0.90862, -0.27325, 0.0),
    4: (46.478, -0.025116, -0.24175, 0.75496, -2.3321, 3.1531, -1.764, 0.0),
    5: (0.35419, -0.47686, 1.6967, -4.2305, 4.9062, -2.2998, 0.0, 0.0),
    7: (49.338, -0.70693, 1.7088, -3.5443, 3.1405, -0.43953, -0.7073, 0.0),
    8: (-23.563, -0.31629, 0.42728, -0.66815, 0.65772, -0.41018, 0.12728, 0.0),
    9: (-3.1097, -0.1026, 0.081848, -0.64602, 1.3694, -1.3783, 0.69435, -0.13623),
    10: (-3.3128, -0.17622, 0.016808, 0.079877, -0.1845, 0.19612, -0.085297, 0.012992),
    11: (-90.0, -0.07376, -0.088799, 0.14125, -0.081786, 0.023735, -0.003432, 0.00019722),
    12: (-6.0053, -0.090485, 0.036498, -0.010792, 0.0023434, -0.00039193, 4.0349e-05, -1.7282e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.483, 0.46, 1.545),  # 1
    (3.764, 0.096, None),
    (INF, 0.274, None),
    (-11.588, 0.397, 1.544),
    (-2.465, -0.24, None),  # 5
    (INF, 0.27, None),
    (-9.905, 0.293, 1.66),
    (5.917, 0.365, None),
    (-2.276, 0.791, 1.584),
    (-0.764, 0.03, None),  # 10
    (6.386, 0.584, 1.639),
    (0.864, 0.7, None),
    (INF, 0.21, 1.517),
    (INF, 0.24, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US10185125B2/embodiment-5")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
