"""Wide-angle lens, 6 elements, 1.75 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.088  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.184991, -0.0714219, 0.0159948, 0.0744179, -0.0644078, 0.0123278, 0.0),
    2: (0.0, 0.3996, -0.117734, 1.98169, -8.01555, 19.3366, -16.4648, 0.0),
    3: (-96.8, -0.19839, -0.448524, -0.907313, 9.24328, -68.9974, 140.373, 0.0),
    4: (1.919, -0.621149, 1.83481, -4.11768, 3.58827, 1.91445, -4.94146, 0.0),
    5: (0.0, -0.831476, 2.07619, -4.27107, 5.47547, -3.56871, 0.926189, 0.0),
    6: (-1.563, -0.400129, 0.779868, -1.18467, 1.15699, -0.665897, 0.163749, 0.0),
    7: (-1.55, -0.332871, 0.397841, -0.437877, 0.48033, -0.383702, 0.121861, 0.0),
    8: (-1.562, -0.300262, 0.362156, -0.405155, 0.394444, -0.279985, 0.0837939, 0.0),
    9: (99.0, 0.174445, -0.355849, 0.82003, -1.01542, 0.644041, -0.164629, 0.0),
    10: (-0.7694, 0.645178, -1.22654, 2.06539, -2.18676, 1.35461, -0.338201, 0.0),
    11: (0.0, -0.810587, 0.848686, -1.52516, 2.0582, -1.72099, 0.771724, -0.142939),
    12: (-3.64, -0.28965, 0.213412, -0.114006, 0.0375651, -0.00738112, 0.000766181, -3.19817e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.672, 0.357, 1.667),  # 1
    (1.301, 0.631, None),
    (11.175, 0.609, 1.546),
    (-1.382, 0.117, None),
    (2.906, 0.18, 1.667),  # 5
    (1.728, 0.021, None),
    (1.688, 0.18, 1.667),
    (1.943, 0.109, None),
    (-16.635, 0.858, 1.546),
    (-0.714, 0.031, None),  # 10
    (1.31, 0.352, 1.667),
    (0.546, 0.359, None),
    (INF, 0.11, 1.518),
    (INF, 0.622, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10890737B2/example-4")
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
