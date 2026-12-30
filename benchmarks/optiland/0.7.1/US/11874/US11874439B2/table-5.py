"""Wide-angle lens, 7 elements, 1.41 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.07  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-33.4622, 0.083833, -0.04596, 0.018745, -0.00541, 0.001094, -0.00015, 1.37e-05, -7.3e-07, 1.72e-08),
    2: (7.9846, 0.30503, -0.26206, 0.14343, -0.00739, -0.05908, 0.069883, -0.04979, 0.018957, -0.00285),
    3: (-99.0, 0.036377, -0.21223, 0.59581, -0.94353, 0.89622, -0.52572, 0.18786, -0.03768, 0.003259),
    4: (57.6311, -0.15272, 1.2863, -4.3212, 8.0484, -8.9196, 5.8803, -2.1608, 0.3558, -0.00739),
    5: (1.5383, -0.11765, 1.3673, -4.2744, 6.577, -6.1483, 9.7207, -19.088, 19.125, -7.3712),
    6: (3.64, 0.15915, -0.30767, 8.0061, -69.698, 364.16, -1159.5, 2263.5, -2505.8, 1205.8),
    8: (-0.4715, 0.052217, -0.33325, 3.5294, -23.273, 94.081, -238.57, 369.91, -318.77, 116.21),
    9: (1.4427, -0.5225, 1.0608, -0.79041, -8.057, 34.045, -64.422, 65.669, -31.059, 3.2173),
    10: (-99.0, -1.0998, 2.0754, -2.7319, -2.4605, 20.827, -62.55, 117.73, -115.82, 44.317),
    11: (-18.8989, -0.46804, 0.64839, 0.89435, -7.0736, 17.124, -23.186, 18.894, -8.6675, 1.7219),
    12: (-22.6285, -0.29508, 0.76629, -0.9371, -0.71299, 4.6585, -7.558, 6.2768, -2.7405, 0.5004),
    13: (-0.1099, -0.11439, 0.54318, -1.0488, 1.6128, -1.9373, 1.7142, -0.95865, 0.28919, -0.03543),
    14: (-4.2328, -0.36458, 0.010435, 0.14093, 0.070166, -0.309, 0.26003, -0.10123, 0.019464, -0.00151),
    15: (-2.6778, -0.31367, 0.26398, -0.15701, 0.073968, -0.02843, 0.008135, -0.00153, 0.000162, -7.3e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2.9384, 0.9957, 1.54),  # 1
    (4.5788, 0.7615, None),
    (26.4268, 0.7039, 1.65),
    (10.134, 0.01, None),
    (1.5571, 0.4556, 1.65),  # 5
    (2.1857, 0.3163, None),
    (INF, 0.1154, None),
    (2.1945, 0.6761, 1.55),
    (-2.3676, 0.1251, None),
    (70.0, 0.2535, 1.67),  # 10
    (1.5656, 0.0118, None),
    (2.3277, 0.848, 1.55),
    (-1.55, 0.6151, None),
    (0.8596, 0.2945, 1.54),
    (0.6382, 0.4035, None),  # 15
    (INF, 0.3, 1.52),
    (INF, 0.071, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11874439B2/table-5")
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
