"""Miniature camera lens, 8 elements, 7.07 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.5374, 0.01268, -0.01628, 0.02771, -0.02677, 0.01612, -0.005907, 0.001241, -0.0001257, 3.173e-06),
    3: (0.0, 0.03507, -0.08087, 0.1487, -0.1701, 0.1274, -0.062, 0.01886, -0.003247, 0.0002402),
    4: (-1.167, 0.006802, -0.08706, 0.1653, -0.1931, 0.1471, -0.07271, 0.02246, -0.003929, 0.0002961),
    5: (-1.894, -0.01477, 0.01125, -0.04636, 0.09208, -0.1, 0.065, -0.02511, 0.005307, -0.0004693),
    6: (0.0, 0.02656, -0.03412, 0.08824, -0.1217, 0.1073, -0.06002, 0.02072, -0.004069, 0.0003534),
    7: (0.0, 0.00478, 0.01477, -0.02503, 0.03723, -0.03284, 0.01764, -0.005539, 0.0008959, -5.667e-05),
    8: (0.0, -0.05827, 0.07459, -0.1572, 0.191, -0.147, 0.07106, -0.02083, 0.003345, -0.0002234),
    9: (0.0, -0.05854, -0.004338, 0.05873, -0.111, 0.1084, -0.06303, 0.02196, -0.004239, 0.0003492),
    10: (0.0, -0.1567, 0.1712, -0.2064, 0.1759, -0.102, 0.03899, -0.009344, 0.001289, -8.028e-05),
    11: (0.0, -0.1237, 0.1102, -0.09251, 0.04866, -0.01549, 0.002704, -0.0001497, -2.206e-05, 2.834e-06),
    12: (0.0, 0.006436, 0.03009, -0.03331, 0.01742, -0.005887, 0.001309, -0.0001841, 1.472e-05, -5.048e-07),
    13: (0.0, -0.02435, 0.02302, -0.007493, 0.0003124, 0.0003786, -0.0001105, 1.447e-05, -9.518e-07, 2.545e-08),
    14: (-2.929, -0.02379, 0.004901, -0.005332, 0.002051, -0.0004219, 4.952e-05, -3.201e-06, 1.039e-07, -1.318e-09),
    15: (0.0, 0.01539, -0.01466, 0.002124, 8.893e-05, -8.358e-05, 1.327e-05, -1.006e-06, 3.819e-08, -5.715e-10),
    16: (0.3555, -0.1043, 0.03533, -0.007633, 0.001042, -8.978e-05, 4.885e-06, -1.635e-07, 3.09e-09, -2.527e-11),
    17: (-9.762, -0.05346, 0.01498, -0.003243, 0.0004809, -4.656e-05, 2.852e-06, -1.061e-07, 2.184e-09, -1.895e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.645, None),  # 1
    (2.77, 0.777, 1.5445),
    (15.118, 0.027, None),
    (3.706, 0.424, 1.6707),
    (2.448, 0.133, None),  # 5
    (8.116, 0.576, 1.5445),
    (-811.77, 0.617, None),
    (-6.13, 0.455, 1.5445),
    (-9.538, 0.28, None),
    (-6.33, 0.36, 1.6707),  # 10
    (-16.015, 0.3, None),
    (INF, 0.583, 1.6142),
    (INF, 0.111, None),
    (2.378, 0.586, 1.5348),
    (4.957, 0.706, None),  # 15
    (7.385, 0.737, 1.5348),
    (2.539, 0.515, None),
    (INF, 0.21, 1.5168),
    (INF, 0.771, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11754808B2/table-11")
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
