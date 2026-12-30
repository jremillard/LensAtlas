"""Miniature camera lens, 5 elements, 4.855 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (0.032365, -2.6867e-05, 0.003634, -0.007465, 0.0088017, -0.0061896, 0.0023186, -0.00037654, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (9445.4, -0.038718, 0.15315, -0.35579, 0.59873, -0.73186, 0.61577, -0.33478, 0.10553, -0.014689, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (4.0586, -0.080813, 0.19017, -0.35785, 0.52113, -0.55555, 0.41274, -0.20103, 0.058055, -0.0076532, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-2.2152, -0.037383, 0.077109, -0.082097, 0.058831, -0.0056763, -0.025187, 0.019185, -0.004412, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (1811.2, -0.045939, 0.0051923, -0.0055701, -0.089183, 0.309, -0.52433, 0.51346, -0.29525, 0.092666, -0.012195, 0.0, 0.0, 0.0, 0.0),
    6: (157.58, -0.042453, -0.010247, 0.020986, -0.045134, 0.052202, -0.036956, 0.015902, -0.0038591, 0.00042074, -3.7091e-06, 0.0, 0.0, 0.0, 0.0),
    7: (164.67, -0.020933, -0.024874, 0.043157, -0.07488, 0.088252, -0.07179, 0.04057, -0.015657, 0.0040276, -0.0006603, 6.2458e-05, -2.5963e-06, 0.0, 0.0),
    8: (-0.068274, -0.017492, -0.038826, 0.12487, -0.19671, 0.19628, -0.13186, 0.061201, -0.019759, 0.0044139, -0.00066838, 6.5471e-05, -3.7442e-06, 9.498e-08, 0.0),
    9: (4.0792, -0.14613, 0.028676, 0.015485, -0.016628, 0.0085665, -0.0028797, 0.00066178, -0.00010526, 1.1527e-05, -8.4496e-07, 3.861e-08, -9.0397e-10, 2.3071e-12, 2.3138e-13),
    10: (-0.94981, -0.13522, 0.0467, -0.011512, 0.0017392, -0.00018968, 5.9656e-05, -2.4752e-05, 6.0725e-06, -9.1627e-07, 8.9543e-08, -5.7222e-09, 2.3168e-10, -5.4059e-12, 5.5456e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.249, 1.04, 1.5444),  # 1
    (120.452, 0.049, None),
    (6.189, 0.245, 1.67),
    (2.879, 0.64, None),
    (56.452, 0.719, 1.5444),  # 5
    (-23.91, 0.494, None),
    (-36.11, 0.993, 1.5444),
    (-2.731, 0.436, None),
    (8.98, 0.829, 1.5346),
    (1.654, 0.501, None),  # 10
    (INF, 0.21, 1.5168),
    (INF, 0.232, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12831099B2/table-9")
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
