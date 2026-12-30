"""Miniature camera lens, 6 elements, 2.08 mm, f/1.99. Optiland 0.7.1.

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
    1: (-2.01e+26, 0.0886, -0.039, 0.0135, -0.00129, -0.0014, 0.000451),
    2: (-1.33e+28, 0.00353, -0.00712, 0.00538, 0.000167, -0.00185, 0.000977),
    3: (-1.78, -0.167, -0.161, 0.281, -0.0802, 0.129, -0.163),
    4: (4.32, -0.249, -0.504, 1.02, -1.06, -3.42, -0.851),
    6: (99.0, -0.0815, -0.527, 1.15, -4.14, -0.114, 0.0),
    7: (-3.97, -0.0664, -1.21, 2.58, -2.49, -1.7, 1.74),
    8: (99.0, -0.0265, -0.43, 0.976, -0.757, -0.222, 0.426),
    9: (-37.7, -0.043, 0.0148, 0.0315, 0.00428, -0.00538, -0.00653),
    10: (1.96, 0.00989, 0.00179, -0.0416, 0.209, -0.137, 0.0201),
    11: (-0.65, 0.419, -0.34, 0.223, 0.011, -0.0482, 0.0277),
    12: (-36.2, -0.151, 0.0191, 0.00808, 0.000771, -0.000672, 2.56e-05),
    13: (-4.22, -0.136, 0.0747, -0.0294, 0.0057, -0.000373, -7.96e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-17.376, 0.55, 1.545),  # 1
    (-12.658, 0.082, None),
    (1.578, 0.342, 1.651),
    (1.601, 0.139, None),
    (INF, 0.03, None),  # 5
    (-11.979, 0.587, 1.545),
    (-0.965, 0.03, None),
    (-234.267, 0.25, 1.651),
    (2.202, 0.232, None),
    (-3.887, 0.849, 1.545),  # 10
    (-0.759, 0.164, None),
    (1.791, 0.368, 1.554),
    (0.589, 0.379, None),
    (INF, 0.11, 1.517),
    (INF, 0.338, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9817215B2/table-1")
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
