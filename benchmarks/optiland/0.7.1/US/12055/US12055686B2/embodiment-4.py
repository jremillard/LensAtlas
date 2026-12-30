"""Miniature camera lens, 7 elements, 4.84 mm, f/1.73. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0273, 8.6504e-05, -0.00039765, 0.00038571, -0.00022229, 7.7422e-05, -1.6811e-05, 2.2157e-06, -1.6297e-07, 5.1125e-09),
    2: (-4.0733, -0.0010878, 6.8509e-06, -8.6966e-06, 2.048e-05, -7.78e-06, 1.416e-06, -1.3686e-07, 6.2713e-09, -7.71e-11),
    3: (-80.7142, 0.0, -1.6712e-226, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (99.0, -0.0017191, 0.00023415, -0.00059739, 0.001926, -0.0024689, 0.0014527, -0.00049285, 8.8967e-05, -6.8129e-06),
    5: (16.1565, -0.024911, -0.0077298, 0.014692, -0.038542, 0.058267, -0.052537, 0.027946, -0.0080642, 0.00096426),
    6: (20.2761, -0.012086, 0.0053573, -0.019057, 0.036666, -0.042007, 0.030129, -0.012976, 0.0030813, -0.00030844),
    7: (99.0, -0.02689, 0.0069069, -0.046422, 0.073843, -0.051958, -0.033093, 0.086981, -0.059101, 0.014471),
    8: (-99.0, -0.026355, -0.0036701, -0.0030742, -0.0029184, 0.010406, -0.015019, 0.010951, -0.0041119, 0.0006531),
    9: (33.9979, -0.028838, 0.003424, -0.09343, 0.21702, -0.26475, 0.18547, -0.075583, 0.016596, -0.0015068),
    10: (-16.2757, 0.0064421, -0.17915, 0.22682, -0.16687, 0.065966, -0.0089913, -0.0020609, 0.00082086, -7.5956e-05),
    11: (-99.0, 0.076022, -0.21197, 0.19303, -0.12576, 0.050144, -0.010984, 0.0011402, -2.2124e-05, -3.3057e-06),
    12: (-27.246, -0.016675, -0.014088, -0.0021064, 0.0037621, -0.0017355, 0.00045681, -6.5568e-05, 4.2808e-06, -6.5726e-08),
    13: (-0.6346, -0.25532, 0.094696, -0.021056, 0.0034591, -0.00045135, 4.5103e-05, -3.1087e-06, 1.2718e-07, -2.2879e-09),
    14: (-0.8846, -0.25113, 0.12215, -0.049764, 0.014385, -0.0027203, 0.00032503, -2.3526e-05, 9.3924e-07, -1.5847e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.8229, 0.8137, 1.55),  # 1
    (6.607, 0.2563, None),
    (-10.9236, 0.24, 1.65),
    (-28.6913, 0.0973, None),
    (5.3654, 0.2644, 1.68),  # 5
    (5.4334, 0.2998, None),
    (-250.0, 0.3977, 1.55),
    (-76.4412, 0.371, None),
    (-8.8618, 0.4179, 1.65),
    (-8.2932, 0.0795, None),  # 10
    (4.3368, 0.3462, 1.68),
    (4.2351, 0.3117, None),
    (2.9385, 0.5018, 1.54),
    (1.7727, 0.4644, None),
    (INF, 0.21, 1.52),  # 15
    (INF, 0.4595, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12055686B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
