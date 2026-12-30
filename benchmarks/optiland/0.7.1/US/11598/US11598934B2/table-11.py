"""Miniature camera lens, 7 elements, 6.85 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.033, -0.00162, 0.00551, -0.01193, 0.014868, -0.01144, 0.005438, -0.00156, 0.000246, -1.6e-05),
    2: (-6.4427, 0.011097, -0.03354, 0.046911, -0.04063, 0.02442, -0.01008, 0.002678, -0.0004, 2.58e-05),
    3: (6.6281, 0.018016, -0.03877, 0.053677, -0.04633, 0.027694, -0.01132, 0.002975, -0.00044, 2.83e-05),
    4: (1.5368, 0.014736, -0.0054, -0.01034, 0.03732, -0.04579, 0.030464, -0.01138, 0.002211, -0.00017),
    5: (-14.6424, 0.010788, -0.00794, 0.018576, -0.02008, 0.017952, -0.01177, 0.005439, -0.00149, 0.000175),
    6: (34.1015, 0.001053, 0.001537, 0.011376, -0.03126, 0.046996, -0.03989, 0.019537, -0.00513, 0.000563),
    7: (-99.0, -0.03026, 0.024261, -0.05993, 0.089559, -0.09139, 0.060712, -0.02506, 0.005807, -0.00058),
    8: (-99.0, -0.03661, 0.031555, -0.05183, 0.055254, -0.04012, 0.018987, -0.00557, 0.000919, -6.4e-05),
    9: (5.8539, -0.0478, 0.018806, -0.00879, 0.002851, -0.00081, 0.000183, -3.2e-05, 4.25e-06, -2.7e-07),
    10: (-3.1326, -0.04443, 0.015048, -0.00487, 0.001335, -0.00033, 6.87e-05, -9.4e-06, 7.17e-07, -2.3e-08),
    11: (-12.2893, -0.00724, -0.00037, 0.000358, -0.00011, 1.32e-05, -3e-07, 4.7e-08, 3.44e-09, -7e-11),
    12: (-13.9664, 0.005718, -0.00335, 0.001626, -0.00043, 6.23e-05, -5.5e-06, 2.85e-07, -8.2e-09, 9.82e-11),
    13: (-0.7279, -0.0286, 0.009067, -0.00118, 9.1e-05, -4.6e-06, 1.54e-07, -3.3e-09, 4.24e-11, -2.4e-13),
    14: (-28.1872, -0.01455, 0.00273, -0.00029, 1.67e-05, -4.6e-07, -1.5e-09, 4.55e-10, -1.1e-11, 9.09e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.4572, 0.9675, 1.55),  # 1
    (14.714, 0.035, None),
    (14.1041, 0.3, 1.67),
    (5.3273, 0.1827, None),
    (17.3644, 0.3429, 1.55),  # 5
    (16.4576, 0.3641, None),
    (61.0782, 0.43, 1.67),
    (51.4796, 0.4414, None),
    (11.1496, 0.47, 1.65),
    (8.772, 0.7363, None),  # 10
    (7.1731, 0.8408, 1.55),
    (-9.0683, 1.08, None),
    (-5.0125, 0.64, 1.54),
    (4.8608, 0.2753, None),
    (INF, 0.21, 1.52),  # 15
    (INF, 0.4839, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11598934B2/table-11")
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
