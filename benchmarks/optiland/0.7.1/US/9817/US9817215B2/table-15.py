"""Miniature camera lens, 6 elements, 1.91 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.095  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-81.2, 0.138, -0.0664, 0.0308, -0.0104, -0.000979, 0.000691),
    2: (-292.0, 0.205, -0.133, -0.0265, 0.0893, -0.111, 0.0643),
    3: (2.78, -0.134, -0.759, 0.388, -0.0816, 0.661, -0.512),
    4: (8.49, -0.411, -0.698, 1.86, -4.65, -3.42, -0.851),
    6: (26.0, -0.114, -0.102, -1.23, 3.53, -0.114, 1.7e-08),
    7: (-30.4, -0.578, -0.372, 0.736, 0.481, -1.7, 1.74),
    8: (67.4, -0.159, -1.74, 4.32, -2.35, -0.661, 0.426),
    9: (0.0, -0.28, -0.133, 0.897, -1.33, 1.12, -0.386),
    10: (-98.2, -0.0688, 0.0317, -0.0688, 0.0643, -0.0776, 0.0463),
    11: (-0.765, 0.457, -0.463, 0.408, -0.0757, -0.039, 0.0104),
    12: (-35400.0, -0.15, 0.0474, 0.00549, -0.00178, -0.000554, 0.000121),
    13: (-5.23, -0.128, 0.0758, -0.0351, 0.00947, -0.00133, 7.85e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-4.655, 0.425, 1.545),  # 1
    (-5.139, 0.137, None),
    (1.507, 0.266, 1.545),
    (1.788, 0.084, None),
    (INF, 0.134, None),  # 5
    (5.339, 0.46, 1.545),
    (-1.785, 0.058, None),
    (-6.327, 0.2, 1.651),
    (3.26, 0.184, None),
    (23.234, 0.678, 1.545),  # 10
    (-0.747, 0.237, None),
    (7.397, 0.396, 1.535),
    (0.769, 0.294, None),
    (INF, 0.11, 1.517),
    (INF, 0.353, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9817215B2/table-15")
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
