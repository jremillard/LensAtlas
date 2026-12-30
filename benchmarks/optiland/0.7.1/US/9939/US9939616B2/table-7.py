"""Miniature camera lens, 6 elements, 4.25 mm, f/2.2. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.6607, -0.005, -0.1001, 0.6777, -2.9453, 7.687, -12.4019, 12.0195, -6.3976, 1.4346),
    2: (-4.1897, -0.0469, -0.2877, 1.5227, -6.9627, 19.1005, -31.3647, 31.4144, -17.6611, 4.2133),
    3: (-9.6686, -0.0174, -0.3443, 1.7699, -7.2601, 18.3864, -27.8972, 25.9316, -13.7111, 3.115),
    4: (0.0, -0.0349, 0.0477, -0.392, 1.6326, -3.8969, 5.7298, -5.2115, 2.7047, -0.619),
    5: (45.141, -0.0753, 0.1424, -1.0429, 4.5955, -12.7638, 21.8099, -22.4795, 12.865, -3.1503),
    6: (-10.4125, 0.0266, -0.0148, 0.1655, -0.7856, 2.1114, -3.5006, 3.506, -1.9134, 0.4369),
    7: (0.0, -0.0374, -0.0725, 0.062, 0.2718, -0.791, 1.0537, -0.8172, 0.3526, -0.066),
    8: (0.0, -0.0026, -0.1368, 0.1425, -0.0236, -0.0526, 0.049, -0.0197, 0.0036, -0.0002),
    9: (0.0, 0.119, -0.1303, 0.0566, -0.0215, 0.0083, -0.0014, -0.0006, 0.0003, -3.3502e-05),
    10: (0.0, -0.1086, 0.2958, -0.3492, 0.2301, -0.0965, 0.0263, -0.0046, 0.0005, -1.9665e-05),
    11: (-6.4363, -0.1467, 0.0715, -0.0137, -0.0083, 0.0057, -0.0014, 0.0002, -1.265e-05, 3.4602e-07),
    12: (-3.6315, -0.1078, 0.0534, -0.0199, 0.0049, -0.0008, 0.0001, -9.2792e-06, 4.9286e-07, -1.1614e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.7971, 0.4253, 1.546),  # 1
    (2.2397, 0.0468, None),
    (2.8795, 0.476, 1.546),
    (-12.0462, 0.03, None),
    (6.8852, 0.24, 1.656),  # 5
    (2.8074, 0.4247, None),
    (-81.471, 0.3161, 1.656),
    (-40.7907, 0.3964, None),
    (10.7644, 0.6062, 1.546),
    (8.4433, 0.2449, None),  # 10
    (1.4261, 0.7037, 1.546),
    (1.2019, 0.33, None),
    (INF, 0.21, None),
    (INF, 0.7206, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9939616B2/table-7")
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
