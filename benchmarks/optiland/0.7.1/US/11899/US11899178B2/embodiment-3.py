"""Miniature camera lens, 6 elements, 8.95 mm, f/1.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.46  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.00037275, -8.8592e-05, 5.3349e-05, -3.1861e-05, 1.1681e-05, -2.8938e-06, 5.0481e-07, -6.3387e-08, 5.7587e-09),
    3: (0.0, 0.0083568, -0.0036953, 0.00045752, 0.00013334, -7.7217e-05, 1.8835e-05, -2.8984e-06, 3.0743e-07, -2.3096e-08),
    4: (0.0, 0.015438, -0.0052549, 0.00034712, 0.00025778, -7.9481e-05, 4.7735e-06, 2.0318e-06, -5.4111e-07, 5.9798e-08),
    5: (0.0, 0.01581, 0.00016007, -0.0070004, 0.0053851, -0.0026763, 0.0010987, -0.00037832, 0.00010106, -1.9664e-05),
    6: (0.0, 0.0071371, 0.0024185, -0.0063118, 0.0042505, -0.0019308, 0.00076332, -0.00026944, 7.5537e-05, -1.5368e-05),
    7: (0.0, -0.00016666, 0.0018175, -0.0017156, 0.0012123, -0.00075395, 0.00036668, -0.00013091, 3.3762e-05, -6.2543e-06),
    8: (0.0, -0.024178, 0.0033128, 0.0030923, -0.0076128, 0.0087978, -0.0066072, 0.0034754, -0.0013152, 0.0003602),
    9: (0.0, -0.03483, 0.0045894, -0.00031502, -0.0015455, 0.00013531, 0.002331, -0.0031207, 0.0021499, -0.00093331),
    10: (0.0, -0.013507, -0.0028835, 0.00074677, 0.0053933, -0.019763, 0.03221, -0.032104, 0.021363, -0.009808),
    11: (0.0, -0.023748, 0.0056138, 0.011038, -0.029839, 0.041471, -0.038752, 0.025597, -0.012151, 0.0041551),
    12: (0.0, -0.046194, 0.015886, 0.011845, -0.03154, 0.038856, -0.031794, 0.018277, -0.0075193, 0.0022231),
    13: (0.0, -0.046109, 0.020296, -0.014482, 0.011222, -0.0066542, 0.0025659, -0.00052134, -1.7529e-05, 4.4847e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -1.8128, None),  # 1
    (4.6671, 2.0643, 1.54),
    (12.8426, 0.2575, None),
    (5.4723, 0.5318, 1.68),
    (3.5495, 0.0463, None),  # 5
    (3.3614, 1.7393, 1.54),
    (19.8776, 0.621, None),
    (3.9487, 0.5073, 1.67),
    (2.154, 1.379, None),
    (-99.66, 1.2, 1.68),  # 10
    (-4.5334, 0.3962, None),
    (-22.4156, 1.0987, 1.68),
    (5.4287, 0.3774, None),
    (INF, 0.21, 1.52),
    (INF, 0.2914, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11899178B2/embodiment-3")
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
