"""Miniature camera lens, 6 elements, 4.22 mm, f/1.8. Optiland 0.7.1.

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
    1: (-0.9599, 0.03235, 0.012835, 0.015356, -0.12721, 0.36214, -0.52818, 0.4247, -0.17907, 0.030425),
    2: (1.0619, -0.14495, 0.25591, -0.18342, -0.39925, 1.5362, -2.4368, 2.1207, -0.97925, 0.18727),
    3: (-0.0626, -0.23653, 0.46069, -0.25783, -0.97043, 3.3158, -5.1473, 4.5192, -2.1405, 0.42554),
    4: (1.1193, -0.12528, 0.19091, 0.84586, -5.461, 16.077, -27.843, 28.797, -16.41, 3.9789),
    5: (23.9968, -0.073489, -0.3943, 2.7931, -11.338, 27.472, -41.436, 38.034, -19.44, 4.2408),
    6: (80.0, -0.17422, 0.075858, 0.30097, -1.8953, 4.3614, -5.7411, 4.4988, -1.9229, 0.34075),
    7: (-64.4979, -0.34181, 0.18941, 0.30194, -1.5023, 2.7389, -2.9031, 1.9395, -0.74746, 0.12295),
    8: (29.8814, -0.32786, 0.19701, 0.0045788, -0.35164, 0.61242, -0.54682, 0.28865, -0.085359, 0.010786),
    9: (80.0, -0.10303, -0.061173, 0.10868, -0.14519, 0.12509, -0.057336, 0.0096542, 0.0012768, -0.00044587),
    10: (-0.9227, 0.033831, -0.073229, 0.081462, -0.074813, 0.052353, -0.021988, 0.0051798, -0.00063565, 3.167e-05),
    11: (-4.5231, -0.12306, 0.093168, -0.051387, 0.022184, -0.0063424, 0.0011331, -0.00012207, 7.2758e-06, -1.8473e-07),
    12: (0.9598, -0.093635, 0.056251, -0.028276, 0.0094926, -0.002123, 0.0003115, -2.8869e-05, 1.5334e-06, -3.537e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.5761, 0.7377, 1.55),  # 1
    (6.6088, 0.0689, None),
    (6.4722, 0.2136, 1.67),
    (3.0168, 0.33, None),
    (10.3773, 0.3953, 1.55),  # 5
    (24.6066, 0.1999, None),
    (13.775, 0.2747, 1.67),
    (8.1339, 0.3748, None),
    (20.2183, 0.5763, 1.55),
    (-1.8624, 0.5504, None),  # 10
    (-1.6082, 0.365, 1.55),
    (5.6915, 0.1332, None),
    (INF, 0.21, 1.52),
    (INF, 0.4602, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11573402B2/table-23")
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
