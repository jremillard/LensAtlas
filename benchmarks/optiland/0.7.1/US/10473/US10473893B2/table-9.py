"""Miniature camera lens, 6 elements, 4.229 mm, f/2.2. Optiland 0.7.1.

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
    1: (-0.69553, -0.0020036, -0.002702, -0.038703, -0.0080858, 0.0085363, 0.030432, -0.028171),
    2: (2.2882, -0.13674, 0.10406, -0.036899, -0.034232, 0.014207, 0.0093084, -0.014604),
    3: (13.834, -0.14765, 0.18984, -0.052064, -0.026204, 0.0056017, 0.009168, -0.017712),
    4: (5.3283, -0.047318, 0.086933, -0.03803, 0.012406, -0.028363, 0.040826, -0.034646),
    5: (0.0, -0.054382, -0.013767, -0.019524, -0.020635, 0.030278, -0.019124, 0.0089491),
    6: (-3.896, -0.068793, -0.034015, 0.0064911, 0.0050744, -0.013474, 0.0085181, -0.0021544),
    7: (-54.749, -0.1314, 0.07705, -0.011058, -0.00076792, 0.0018212, -0.0013697, 0.00026591),
    8: (-69.877, -0.10901, 0.057258, -0.0035726, -0.0022648, -7.5426e-05, 0.00018445, -2.6605e-05),
    9: (-2.3614, -0.065083, 6.5637e-05, -0.0010409, -0.0013672, 0.00064104, -0.00016491, 1.0379e-06),
    10: (0.0, 0.027583, -0.031373, 0.0089768, -0.0015674, 0.00017588, -1.5385e-05, 1.1125e-06),
    11: (-1.2931, 0.020024, -0.015381, 0.0059418, -0.00097402, 9.1513e-05, -4.2222e-06, -2.6856e-08),
    12: (-23.31, 0.0051495, -0.008311, 0.0026935, -0.00050598, 5.3001e-05, -2.6849e-06, 5.0672e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.914, 0.424, 1.5439),  # 1
    (5.216, 0.05, None),
    (4.548, 0.184, 1.6448),
    (2.851, 0.468, None),
    (20.055, 0.549, 1.713),  # 5
    (-4.495, 0.309, None),
    (-4.509, 0.306, 2.1021),
    (-6.924, 0.425, None),
    (2.954, 0.448, 1.5352),
    (18.185, 1.011, None),  # 10
    (-1.464, 0.276, 1.5352),
    (-18.701, 0.35, None),
    (INF, 0.21, 1.5168),
    (INF, 0.14, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10473893B2/table-9")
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
