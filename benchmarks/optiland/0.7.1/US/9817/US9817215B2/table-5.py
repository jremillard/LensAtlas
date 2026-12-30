"""Miniature camera lens, 6 elements, 2.09 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2450.0, 0.183, -0.0963, 0.0466, -0.00613, -0.00287, -0.00175),
    2: (-3730.0, 0.164, -0.123, 0.0235, 0.0986, -0.14, 0.0559),
    3: (1.5, -0.208, -0.461, 0.987, -1.04, 0.41, 0.135),
    4: (4.46, -0.431, -0.373, 1.04, -2.78, -3.42, -0.851),
    6: (-17.1, -0.148, 0.224, -3.01, 5.9, -0.114, -7.77e-10),
    7: (7.76, -0.519, -0.0147, 1.04, -0.768, -1.7, 1.74),
    8: (39.5, -0.806, 0.165, 2.68, -2.5, -0.212, 0.426),
    9: (-467.0, -0.414, 0.305, 0.302, -0.561, 0.105, 0.22),
    10: (-50.1, -0.0499, -0.0661, 0.0085, 0.147, -0.237, 0.0922),
    11: (-0.773, 0.443, -0.435, 0.346, 0.0259, -0.0603, -0.00504),
    12: (-232000.0, -0.152, 0.0699, -0.00513, -0.000654, -0.000449, 9.96e-05),
    13: (-5.77, -0.12, 0.0674, -0.0291, 0.00641, -0.000568, 5.92e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-16.39, 0.359, 1.539),  # 1
    (-13.316, 0.056, None),
    (1.434, 0.375, 1.63),
    (1.349, 0.188, None),
    (INF, -0.001, None),  # 5
    (5.339, 0.432, 1.545),
    (-2.049, 0.088, None),
    (-4.998, 0.2, 1.651),
    (14.945, 0.224, None),
    (-6.532, 0.608, 1.545),  # 10
    (-0.718, 0.162, None),
    (10.812, 0.544, 1.535),
    (0.806, 0.301, None),
    (INF, 0.11, 1.517),
    (INF, 0.404, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9817215B2/table-5")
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
