"""Miniature camera lens, 6 elements, 7.5 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.722, 0.03363, -0.01134, 0.03511, -0.05763, 0.05913, -0.03772, 0.01456, -0.00312, 0.00028),
    2: (-8.224, -0.09651, 0.2771, -0.4272, 0.4893, -0.4261, 0.2588, -0.1001, 0.02186, -0.00204),
    3: (-14.48, -0.1271, 0.281, -0.3962, 0.5133, -0.5534, 0.4086, -0.1817, 0.04324, -0.00416),
    4: (4.656, -0.06296, 0.1821, -0.7247, 2.334, -4.565, 5.544, -4.125, 1.742, -0.3216),
    5: (0.9066, -0.08102, 0.2303, -0.919, 2.944, -5.787, 7.108, -5.368, 2.295, -0.4303),
    6: (-13.13, -0.07446, 0.2117, -0.7313, 2.227, -4.224, 4.928, -3.445, 1.31, -0.2091),
    7: (0.1947, -0.2501, 0.09028, 0.4611, -1.698, 3.634, -4.935, 4.014, -1.784, 0.3292),
    8: (-5.542, -0.1762, 0.1992, 0.00284, -0.1948, 0.3624, -0.3861, 0.2219, -0.0654, 0.00805),
    9: (-13.63, -0.00598, -0.06885, 0.1896, -0.324, 0.3162, -0.1793, 0.05979, -0.01097, 0.00086),
    10: (-2.303, 0.09058, -0.4749, 0.7342, -0.6912, 0.4179, -0.1616, 0.03894, -0.00536, 0.00032),
    11: (7.855, 0.04068, -0.5016, 0.6667, -0.4663, 0.2057, -0.05875, 0.01052, -0.00107, 5e-05),
    12: (-11.38, -0.08159, -0.01176, -0.01588, 0.0634, -0.05131, 0.02032, -0.00447, 0.00053, -3e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.875, 1.236, 1.54),  # 1
    (-15.418, 0.033, None),
    (12.469, 0.23, 1.66),
    (3.746, 0.246, None),
    (7.572, 0.23, 1.64),  # 5
    (4.306, 1.107, None),
    (14.658, 0.267, 1.54),
    (2.864, 1.075, None),
    (-4.525, 0.587, 1.64),
    (-4.525, 0.03, None),  # 10
    (-25.024, 0.518, 1.54),
    (49.959, 0.38, None),
    (INF, 0.11, None),
    (INF, 0.35, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12276864B2/table-7")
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
