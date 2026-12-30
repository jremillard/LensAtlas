"""Miniature camera lens, 5 elements, 3.06 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.2668, 0.097462, 1.0082, -7.7237, 38.79, -110.34, 163.83, -96.982),
    2: (-24.6084, 0.18084, -0.33116, -0.78112, 7.2805, -26.902, 40.614, -17.204),
    3: (-99.12, -0.29087, 1.3198, -14.321, 75.033, -225.19, 334.99, -167.66),
    4: (-85.36, -0.20392, -0.66358, 8.588, -53.153, 174.44, -294.14, 209.57),
    5: (-100.0, -0.68442, 0.54893, 0.57538, -11.135, 36.267, -53.232, 28.651),
    6: (-1.6781, -0.67776, 0.99467, -1.8899, 2.4717, -1.5766, 0.43798, -0.047918),
    7: (-3.1864, -0.21781, 0.21654, -0.27748, 0.14636, -0.018613, -0.0062067, 0.0013508),
    8: (-7.5114, -0.39383, 0.72158, -0.65083, 0.32096, -0.08851, 0.012707, -0.00073672),
    9: (-1.1704, 0.22116, -0.05289, 0.0060788, -0.0003452, 8.6718e-06, 2.803e-08, 2.0577e-08),
    10: (156.8206, 0.018798, -0.026606, 0.0063884, -0.00063538, 2.5139e-05, -9.8651e-07, -5.5395e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.025, 0.4542, 1.5),  # 1
    (2.6841, 0.2029, None),
    (-116.1146, 0.2181, 1.54),
    (197.3175, 0.2676, None),
    (-113.2418, 0.2304, 1.64),  # 5
    (4.7083, 0.299, None),
    (3.0829, 0.6616, 1.54),
    (-1.1511, 0.2625, None),
    (-0.7493, 0.24, 1.54),
    (69.547, 0.2053, None),  # 10
    (INF, 0.21, 1.52),
    (INF, 0.3514, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US10088653B2/example-5")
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
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
