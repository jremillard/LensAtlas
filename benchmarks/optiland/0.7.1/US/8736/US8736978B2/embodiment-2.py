"""Miniature camera lens, 5 elements, 3.88 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.090618, -0.005477, 0.062562, -0.10468, -0.0044982, 0.21804, -0.22589, 0.0),
    3: (-18.994, -0.10611, 0.094004, -0.03682, -0.035998, 0.014877, -0.053215, 0.0),
    4: (-54.931, -0.19305, 0.20225, 0.11215, -0.17022, -0.10814, 0.15134, 0.0),
    5: (-5.8532, -0.15639, 0.39267, -0.12422, 0.059702, 0.0025292, 0.039534, 0.0),
    6: (20.0, -0.14372, -0.1814, 0.74513, -1.8383, 2.8644, -1.9346, 0.37936),
    7: (2.0929, -0.047035, -0.046313, 0.06814, 0.090268, -0.0062663, -0.028534, 0.0),
    8: (-3.6177, -0.14908, 0.045271, 0.17914, -0.093441, -0.017135, 0.002876, 0.0037245),
    9: (-0.76011, 0.10879, -0.0349, 0.034395, 0.017041, -0.0051615, -0.0058079, 0.00085009),
    10: (-14.084, -0.22137, 0.15633, -0.12221, 0.076115, -0.026469, 0.0046455, -0.00032607),
    11: (-7.5737, -0.10162, 0.048426, -0.022633, 0.0078348, -0.001748, 0.00022427, -1.2325e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.257, None),  # 1
    (1.325, 0.44, 1.53),
    (4.035, 0.15, None),
    (3.547, 0.22, 1.65),
    (2.088, 0.351, None),  # 5
    (-14.711, 0.341, 1.53),
    (-2.38, 0.336, None),
    (-0.775, 0.32, 1.634),
    (-1.014, 0.137, None),
    (1.798, 0.75, 1.53),  # 10
    (1.451, 0.6, None),
    (INF, 0.2, 1.517),
    (INF, 0.727, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8736978B2/embodiment-2")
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
