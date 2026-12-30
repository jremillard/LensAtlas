"""Miniature camera lens, 6 elements, 7.24 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.0021773, -0.013097, 0.032686, -0.050417, 0.046184, -0.02442, 0.0072266, -0.0010857, 6.0962e-05),
    2: (0.0, 0.0022226, -0.029026, 0.080766, -0.14402, 0.15891, -0.10424, 0.039534, -0.0080164, 0.0006729),
    3: (-0.1661, 0.0062359, 0.00068323, -0.028126, 0.084411, -0.1359, 0.13068, -0.074047, 0.022426, -0.0027863),
    4: (7.582, -0.037167, 0.01552, 0.14978, -0.41233, 0.53016, -0.39483, 0.17229, -0.040399, 0.0038496),
    5: (24.7744, -0.02843, 0.014506, 0.17301, -0.43816, 0.52238, -0.34615, 0.12377, -0.018741, 0.0),
    6: (3.4371, 0.0022266, 0.0057833, -0.0078619, 0.2461, -0.8455, 1.3781, -1.2145, 0.56658, -0.11065),
    8: (-99.0, -0.057341, -0.081722, 0.37553, -0.92151, 1.4707, -1.4837, 0.92398, -0.32057, 0.046875),
    9: (87.2913, -0.053624, -0.10121, 0.39998, -0.90021, 1.2946, -1.1642, 0.63534, -0.19082, 0.024053),
    10: (18.5113, 0.019484, -0.075597, 0.10616, -0.14139, 0.12177, -0.066834, 0.021902, -0.0038215, 0.00027106),
    11: (0.0, 0.02546, -0.043646, 0.03094, -0.023348, 0.011661, -0.0039405, 0.00083793, -9.6819e-05, 4.5566e-06),
    12: (27.7929, -0.10121, 0.019199, -0.0053091, 0.0035827, -0.002358, 0.0007009, -0.0001002, 6.8997e-06, -1.8475e-07),
    13: (-2.8422, -0.10796, 0.03611, -0.010622, 0.0022241, -0.00033832, 3.3892e-05, -2.0007e-06, 6.1455e-08, -7.4012e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.7778, 0.3428, 1.55),  # 1
    (3.701, 0.12, None),
    (2.2376, 0.7656, 1.55),
    (13.1085, 0.0362, None),
    (7.8528, 0.342, 1.67),  # 5
    (2.9369, 0.2986, None),
    (INF, 0.325, None),
    (76.9729, 0.3076, 1.55),
    (18.4104, 0.9764, None),
    (-7.3316, 0.4565, 1.67),  # 10
    (-4.0626, 0.5594, None),
    (11.3366, 0.4686, 1.55),
    (3.1367, 1.5641, None),
    (INF, 0.3, 1.52),
    (INF, 0.3397, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11650398B2/table-10")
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
