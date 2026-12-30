"""Wide-angle lens, 7 elements, 1.35 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.067  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-28.4156, 0.057094, -0.02446, 0.007697, -0.00169, 0.000257, -2.7e-05, 1.81e-06, -7.2e-08, 1.26e-09),
    2: (7.8031, 0.24836, -0.17763, 0.040114, 0.10143, -0.16026, 0.13716, -0.07414, 0.022322, -0.0028),
    3: (99.0, 0.037215, -0.20059, 0.5278, -0.79889, 0.72817, -0.41109, 0.14168, -0.02748, 0.002311),
    4: (66.1075, -0.11127, 0.97322, -2.8252, 3.7261, -1.1403, -2.9441, 3.9723, -2.0281, 0.3897),
    5: (1.5575, -0.10595, 1.2088, -4.3818, 12.159, -33.835, 76.889, -109.25, 83.251, -26.145),
    6: (3.2977, 0.14585, -0.10418, 4.0591, -24.508, 62.065, 54.461, -637.2, 1292.1, -885.75),
    8: (-0.0492, 0.055862, -0.47366, 5.983, -42.996, 187.68, -508.62, 835.0, -758.26, 291.11),
    9: (1.4436, -0.60433, 1.3413, 0.96727, -25.948, 103.72, -219.44, 274.13, -189.33, 55.127),
    10: (-99.0, -1.1925, 2.4944, -1.5798, -19.18, 86.82, -211.36, 325.48, -281.15, 100.92),
    11: (-18.8325, -0.59862, 1.2504, -0.37784, -5.5137, 15.449, -21.006, 16.608, -7.3783, 1.4405),
    12: (-30.9287, -0.34063, 0.76225, -0.02805, -4.2545, 11.658, -15.705, 11.91, -4.8865, 0.84771),
    13: (0.0637, -0.14172, 0.61695, -1.3911, 2.3642, -3.0285, 2.8191, -1.6444, 0.51421, -0.06504),
    14: (-3.9576, -0.45416, 0.11751, -0.19514, 0.79406, -1.2011, 0.8911, -0.35275, 0.072009, -0.006),
    15: (-2.536, -0.37969, 0.33995, -0.20402, 0.08865, -0.02938, 0.007335, -0.00127, 0.000131, -6e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2.9212, 1.2407, 1.54),  # 1
    (4.6339, 0.8118, None),
    (-52.309, 0.7832, 1.65),
    (12.0549, 0.01, None),
    (1.6012, 0.4777, 1.65),  # 5
    (2.5788, 0.3085, None),
    (INF, 0.0791, None),
    (2.1739, 0.7428, 1.55),
    (-2.1312, 0.0903, None),
    (-38.0054, 0.23, 1.67),  # 10
    (1.5469, 0.0112, None),
    (2.1625, 0.7861, 1.55),
    (-1.6798, 0.622, None),
    (0.8171, 0.2592, 1.54),
    (0.6156, 0.3824, None),  # 15
    (INF, 0.3, 1.52),
    (INF, 0.1, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11874439B2/table-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
print(json.dumps(out))
