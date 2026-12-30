"""Projection lens, 19 elements, 7.5 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 25
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 3.3256e-05, -5.79e-08, 1.2997e-10, -2.1688e-13, 1.8817e-16, -3.0571e-20, -1.0706e-22),
    4: (-1.00837, -1.0809e-05, 2.9465e-07, -1.247e-09, 4.1291e-12, -2.4272e-14, 6.6583e-17, -6.1009e-20),
    19: (0.0, 5.1226e-05, 6.2372e-08, -1.3124e-09, -5.1802e-12, 9.5519e-14, -3.9461e-16, 5.8023e-19),
    20: (0.0, 7.4148e-05, -3.6237e-07, 1.4207e-09, -1.302e-11, 9.0924e-14, -3.0403e-16, 3.9255e-19),
    34: (0.0, -2.0267e-05, -3.3623e-08, 1.2964e-10, -3.7645e-13, 1.5451e-15, 1.9887e-18, -7.2994e-21),
    35: (0.0, -6.4477e-06, -1.7938e-08, 1.6605e-12, 6.2699e-13, -3.2141e-15, 1.0281e-17, -9.9639e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (57.577, 3.5, 1.812),  # 1
    (28.706, 6.13, None),
    (54.184, 3.2, 1.585),
    (11.297, 28.2, None),
    (158.432, 2.5, 1.854),  # 5
    (16.159, 6.5, 1.597),
    (-13.205, 0.65, None),
    (-10.885, 1.2, 1.854),
    (51.254, 7.4, 1.597),
    (-18.016, 0.5, None),  # 10
    (161.099, 9.9, 1.44),
    (-22.171, 11.15, None),
    (56.033, 6.0, 1.854),
    (4721.526, 6.0, None),
    (26.127, 6.5, 1.816),  # 15
    (49.952, 19.81, None),
    (-28.664, 1.5, 1.489),
    (40.575, 8.4, None),
    (-45.637, 3.0, 1.585),
    (96.068, 6.32, None),  # 20
    (-201.101, 8.0, 1.812),
    (-25.619, 0.5, None),
    (29.299, 6.6, 1.81),
    (362.374, 16.55, None),
    (INF, 5.11, None),  # 25
    (-34.603, 2.0, 1.761),
    (26.606, 4.2, 1.591),
    (-23.634, 2.0, None),
    (-15.003, 1.5, 1.839),
    (26.81, 8.0, 1.597),  # 30
    (-24.598, 0.5, None),
    (68.959, 9.5, 1.597),
    (-28.519, 1.0, None),
    (-80.302, 6.2, 1.585),
    (-28.806, 2.0, None),  # 35
    (INF, 35.0, 1.518),
    (INF, 2.0, None),
    (INF, 17.7, 1.812),
    (INF, 0.5, None),  # 39
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9958652B2/example-2")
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
