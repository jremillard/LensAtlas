"""Miniature camera lens, 6 elements, 5.53 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.0282, 0.0012951, -0.0035104, 0.015762, -0.03246, 0.039367, -0.029264, 0.013011, -0.0031838, 0.00032392),
    3: (-98.6762, -0.027128, 0.022283, 0.030681, -0.11328, 0.16961, -0.15047, 0.079641, -0.023134, 0.0028362),
    4: (59.9057, -0.071588, 0.085309, -0.048256, 0.017057, -0.0094573, 0.0080439, -0.0029767, -2.0257e-05, 0.00018417),
    5: (2.7399, -0.033126, 0.044181, 0.11411, -0.53561, 1.2083, -1.6349, 1.3222, -0.58634, 0.10994),
    6: (98.9974, -0.062929, -0.010857, 0.17639, -0.74212, 1.6161, -2.0959, 1.6146, -0.68425, 0.12315),
    7: (-91.4248, -0.082356, 0.048956, -0.083555, 0.099145, -0.090021, 0.051014, -0.012638, -0.0016691, 0.0011495),
    8: (-35.7906, -0.12158, 0.081975, -0.10772, 0.12084, -0.10385, 0.062719, -0.023882, 0.0049772, -0.00042632),
    9: (0.0, -0.11733, 0.076445, -0.083828, 0.079799, -0.055318, 0.026483, -0.008001, 0.0013484, -9.5996e-05),
    10: (-78.4964, -0.05209, 0.00079491, 0.0049153, -0.0084682, 0.0054755, -0.0018918, 0.00036774, -3.5534e-05, 1.1902e-06),
    11: (-0.7713, 0.0034464, -0.011622, 0.012754, -0.007775, 0.0029073, -0.00062919, 7.6359e-05, -4.7928e-06, 1.1935e-07),
    12: (-2.9958, -0.04686, 0.02203, -0.0055076, 0.0012701, -0.00024012, 3.0442e-05, -2.35e-06, 9.9999e-08, -1.8053e-09),
    13: (65.2586, 0.0085244, -0.0088352, 0.0034441, -0.00089684, 0.0001497, -1.5818e-05, 1.0145e-06, -3.5485e-08, 5.1086e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.6228, None),  # 1
    (1.9399, 0.9142, 1.55),
    (8.9361, 0.1053, None),
    (11.0739, 0.3, 1.67),
    (4.2009, 0.378, None),  # 5
    (35.7621, 0.401, 1.55),
    (844.8421, 0.3214, None),
    (30.1778, 0.37, 1.67),
    (22.6887, 0.5241, None),
    (14.7545, 0.7931, 1.55),  # 10
    (-2.2881, 0.5008, None),
    (-1.3771, 0.501, 1.54),
    (-32.8303, 0.6149, None),
    (INF, 0.21, 1.52),
    (INF, 0.2805, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11573398B2/example-3")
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
