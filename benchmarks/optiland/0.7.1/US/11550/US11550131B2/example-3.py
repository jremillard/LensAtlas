"""Miniature camera lens, 6 elements, 4.61 mm, f/1.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-9.9987, 0.1067, -0.10027, 0.075286, -0.04541, 0.014623, -0.00182, 0.0, 0.0, 0.0),
    3: (-5.8312, -0.00869, -0.01946, -0.00891, 0.011026, -0.00203, 0.0, 0.0, 0.0, 0.0),
    4: (-7.4169, -0.00281, -0.01123, -0.01729, 0.022708, -0.00595, 0.0, 0.0, 0.0, 0.0),
    5: (2.2405, 0.007402, -0.04053, 0.038945, -0.02747, 0.010862, -0.0018, 0.0, 0.0, 0.0),
    6: (-26.2678, -0.03838, 0.003581, 0.034745, -0.05332, 0.02836, -0.00485, 0.0, 0.0, 0.0),
    7: (-7.8806, -0.0314, 0.047962, -0.03221, 0.013752, -0.00597, 0.002002, 0.0, 0.0, 0.0),
    8: (8.0, -0.0172, -0.04425, 0.056546, -0.0303, 0.0088, -0.0017, 0.000196, 0.0, 0.0),
    9: (-40.5127, 0.018217, -0.13456, 0.1302, -0.0727, 0.027363, -0.00621, 0.000635, 0.0, 0.0),
    10: (0.0, 0.14697, -0.24683, 0.14191, -0.0471, 0.008682, -0.00082038, 2.92e-05, 6.1342e-07, -4.9918e-08),
    11: (0.0, 0.17443, -0.13815, 0.053624, -0.01207, 0.001574, -0.00012074, 5.39e-06, -1.2952e-07, 1.2976e-09),
    12: (-2.3989, -0.09682, 0.013381, 0.020203, -0.02026, 0.00904, -0.0022151, 0.000301, -2.0965e-05, 5.7625e-07),
    13: (-5.0861, -0.05227, 0.013705, -0.00143, -0.00082, 0.00037, -6.6744e-05, 6.17e-06, -2.849e-07, 5.1849e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.3675, None),  # 1
    (2.1543, 0.4778, 1.54),
    (3.1467, 0.197, None),
    (3.8436, 0.6498, 1.54),
    (-9.9299, 0.033, None),  # 5
    (9.8047, 0.253, 1.67),
    (3.2176, 0.4053, None),
    (45.793, 0.4334, 1.58),
    (-10.3081, 0.3516, None),
    (-177.996, 0.917, 1.54),  # 10
    (-24.0436, 0.1242, None),
    (2.4688, 0.7778, 1.54),
    (1.5489, 0.5206, None),
    (INF, 0.1283, 1.52),
    (INF, 0.6161, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11550131B2/example-3")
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
