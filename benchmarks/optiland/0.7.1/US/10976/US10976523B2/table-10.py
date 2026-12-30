"""Miniature camera lens, 7 elements, 4.05 mm, f/1.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0712, -0.010419, 0.00658, -0.02428, 0.017703, -0.0051589, -0.0034011, 0.0028552, -0.00078159, 7.907e-05),
    2: (2.5319, 0.0080457, -0.0736, 0.093041, -0.1922, 0.24878, -0.17606, 0.069797, -0.014737, 0.0012977),
    3: (-89.1924, -0.012298, -0.049882, 0.074272, -0.15806, 0.25533, -0.22413, 0.10811, -0.02734, 0.0028682),
    4: (-24.4014, -0.0098702, -0.084078, 0.21831, -0.51098, 0.87583, -0.92974, 0.58082, -0.19695, 0.028178),
    6: (-0.9842, -0.051258, 0.014058, -0.089672, 0.14355, -0.15358, 0.081286, 0.0026488, -0.017449, 0.0045141),
    7: (19.2883, -0.0061892, -0.073818, 0.21874, -0.70045, 1.2133, -1.2646, 0.80457, -0.28501, 0.042772),
    8: (13.5457, 0.047062, -0.43064, 0.50438, 0.61294, -3.018, 4.5984, -3.5509, 1.4032, -0.22735),
    9: (36.026, 0.22861, -1.0989, 2.0886, -2.4896, 1.8336, -0.71091, 0.082584, 0.025102, -0.0061091),
    10: (5.2644, 0.17894, -0.59524, 0.999, -1.1907, 0.96266, -0.50943, 0.16862, -0.031616, 0.0025367),
    11: (-99.0, 0.01381, -0.03157, 0.0473, -0.077242, 0.065563, -0.031424, 0.0089212, -0.0014217, 9.8258e-05),
    12: (-22.1905, -0.049424, 0.063895, -0.21821, 0.24874, -0.15232, 0.054305, -0.010915, 0.001098, -3.9223e-05),
    13: (-11.0175, 0.14014, -0.076661, -0.096563, 0.11772, -0.052584, 0.011344, -0.0010172, -1.0025e-05, 5.1771e-06),
    14: (-0.0405, 0.11004, -0.047397, -0.15339, 0.19918, -0.10774, 0.031855, -0.00537, 0.00048533, -1.8277e-05),
    15: (-34.1655, 0.066361, -0.16204, 0.12178, -0.050787, 0.012846, -0.0019989, 0.00018491, -9.1732e-06, 1.827e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.9213, 0.6593, 1.55),  # 1
    (4.9906, 0.1, None),
    (7.6168, 0.2, 1.67),
    (3.2, 0.1, None),
    (INF, 0.1, None),  # 5
    (2.1143, 0.4373, 1.55),
    (7.3283, 0.5549, None),
    (-4.9629, 0.2181, 1.65),
    (-8.8582, 0.1, None),
    (5.0972, 0.45, 1.55),  # 10
    (3.9062, 0.212, None),
    (3.0112, 0.6086, 1.65),
    (-5.9377, 0.2671, None),
    (-2.7856, 0.2, 1.54),
    (2.6859, 0.77, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10976523B2/table-10")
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
