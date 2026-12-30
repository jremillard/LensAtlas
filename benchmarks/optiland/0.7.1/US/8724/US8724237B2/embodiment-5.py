"""Miniature camera lens, 6 elements, 4.19 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.68116, -0.0079176, -0.012698, 0.021123, -0.060167, 0.038868, -0.013924, 0.0),
    3: (-29.596, -0.062401, -0.054972, -0.0082899, 0.075451, -0.041636, 0.0011808, 0.0),
    4: (-89.131, -0.10452, -0.038267, 0.091065, 0.028642, -0.030072, -0.00075516, 0.0),
    5: (-3.9351, 0.0086084, -0.17239, 0.36346, -0.34443, 0.17481, -0.040126, 0.0),
    6: (3.0, 0.018381, -0.14464, 0.14077, -0.10918, 0.048993, -0.0061398, 0.0),
    7: (0.89683, -0.070222, 0.078981, -0.17718, 0.18359, -0.094853, 0.018228, 0.0),
    8: (-23.477, -0.10302, 0.021443, -0.004125, -0.029575, 0.023872, -0.011166, 0.0),
    9: (-30.0, -0.072677, -0.043234, 0.047916, -0.036734, 0.013705, -0.00095977, 6.5294e-05),
    10: (-13.051, -0.010626, -0.048302, -0.015008, 0.051767, -0.02312, 0.0044772, -0.00067817),
    11: (-3.8419, -0.06948, 0.0068828, -0.02716, 0.040938, -0.017837, 0.0032063, -0.00021906),
    12: (-1.0, 0.0034288, -0.15139, 0.14424, -0.067123, 0.016361, -0.0019082, 7.8119e-05),
    13: (-6.4072, -0.059157, 0.015602, -0.0025967, 0.0001166, 1.9128e-05, -2.4181e-06, 8.8414e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.198, None),  # 1
    (1.975, 0.514, 1.544),
    (3.885, 0.105, None),
    (6.675, 0.443, 1.544),
    (-4.351, 0.04, None),  # 5
    (-96.321, 0.235, 1.634),
    (2.828, 0.283, None),
    (3.594, 0.358, 1.607),
    (4.189, 0.321, None),
    (-3.258, 0.845, 1.544),  # 10
    (-0.908, 0.035, None),
    (17.644, 0.662, 1.544),
    (1.054, 0.7, None),
    (INF, 0.2, 1.517),
    (INF, 0.736, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8724237B2/embodiment-5")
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
