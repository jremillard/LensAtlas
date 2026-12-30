"""Miniature camera lens, 8 elements, 6.91 mm, f/2.1. Optiland 0.7.1.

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
    2: (-0.6388, 0.01003, -0.01073, 0.02043, -0.02147, 0.01409, -0.00572, 0.001383, -0.0001783, 8.803e-06),
    3: (0.0, 0.03388, -0.07991, 0.1481, -0.1706, 0.1278, -0.06207, 0.01882, -0.003232, 0.0002391),
    4: (-0.7721, 0.009396, -0.08298, 0.1607, -0.1907, 0.1463, -0.07268, 0.02253, -0.003957, 0.0002998),
    5: (-2.234, -0.01071, 0.01131, -0.04511, 0.09025, -0.09848, 0.06448, -0.02527, 0.005435, -0.0004881),
    6: (0.0, 0.01658, -0.02473, 0.06945, -0.09819, 0.09412, -0.05773, 0.02173, -0.004608, 0.000429),
    7: (0.0, -0.001233, 0.01259, -0.01969, 0.0344, -0.03239, 0.0178, -0.005514, 0.0008698, -4.935e-05),
    8: (0.0, -0.04436, 0.04337, -0.1009, 0.144, -0.1291, 0.0717, -0.0238, 0.00428, -0.0003129),
    9: (0.0, -0.07505, 0.02311, 0.042, -0.1034, 0.1065, -0.06293, 0.02219, -0.004349, 0.0003638),
    10: (0.0, -0.1263, 0.1558, -0.185, 0.1555, -0.09316, 0.03841, -0.01007, 0.00149, -9.585e-05),
    11: (0.0, -0.07724, 0.09313, -0.08937, 0.04942, -0.01645, 0.002923, -5.02e-05, -7.374e-05, 8.875e-06),
    12: (0.0, -0.0001152, 0.03297, -0.03424, 0.01689, -0.005606, 0.0013, -0.0001927, 1.543e-05, -4.679e-07),
    13: (0.0, -0.01851, 0.01865, -0.006673, 0.0003899, 0.0003525, -0.0001098, 1.47e-05, -9.742e-07, 2.611e-08),
    14: (-1.545, -0.03884, 0.007929, -0.005476, 0.002053, -0.0004192, 4.94e-05, -3.249e-06, 9.983e-08, -5.957e-10),
    15: (0.0, -0.0004668, -0.008391, 0.00106, 0.0001615, -8.017e-05, 1.279e-05, -1.028e-06, 4.179e-08, -6.702e-10),
    16: (0.0, -0.06833, 0.02878, -0.007224, 0.001053, -9.082e-05, 4.827e-06, -1.631e-07, 3.38e-09, -2.71e-11),
    17: (-22.9, -0.04111, 0.01276, -0.002995, 0.0004626, -4.618e-05, 2.941e-06, -1.146e-07, 2.395e-09, -1.76e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.645, None),  # 1
    (2.767, 0.795, 1.5445),
    (13.825, 0.028, None),
    (4.052, 0.475, 1.6707),
    (2.554, 0.187, None),  # 5
    (7.994, 0.496, 1.5445),
    (-28.836, 0.466, None),
    (-6.006, 0.643, 1.5445),
    (-8.4, 0.164, None),
    (-12.633, 0.39, 1.6707),  # 10
    (-10.782, 0.379, None),
    (-10.98, 0.685, 1.6142),
    (-20.686, 0.106, None),
    (2.989, 0.602, 1.5348),
    (4.646, 0.756, None),  # 15
    (-16.886, 0.714, 1.5348),
    (4.118, 0.442, None),
    (INF, 0.21, 1.5168),
    (INF, 0.494, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11754808B2/table-3")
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
