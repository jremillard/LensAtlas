"""Miniature camera lens, 6 elements, 3.895 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.0016567, -0.2044, 2.5849, -19.758, 91.691, -262.57, 452.28, -429.27, 172.38),
    2: (0.0, -0.0777, -0.24098, 1.4155, -8.2446, 28.974, -63.292, 83.876, -61.631, 19.381),
    3: (0.0, -0.070589, 0.54321, -7.2853, 39.327, -126.02, 249.1, -297.2, 196.82, -55.464),
    4: (0.0, 0.14475, 0.13599, -2.3579, 6.9494, -7.1482, -4.8737, 18.43, -16.165, 4.9465),
    5: (0.0, 0.017359, -0.31957, 1.5109, -6.5529, 17.303, -25.952, 20.838, -7.8914, 0.89715),
    6: (0.0, -0.30557, 0.39703, -0.016392, -1.2823, 3.0586, -3.8249, 2.8165, -1.1593, 0.20559),
    7: (1.2641, -0.31659, 2.224, -7.4976, 16.934, -25.43, 24.694, -14.789, 4.9489, -0.70932),
    8: (4.8932, -0.39149, 1.6848, -4.5236, 7.9982, -9.2258, 6.8336, -3.118, 0.79471, -0.086432),
    9: (-15.471, 0.13545, -0.43097, 0.46692, -0.23572, -0.014294, 0.07001, -0.031048, 0.0058273, -0.00041373),
    10: (9.8033, 0.48606, -1.1512, 1.5121, -1.2404, 0.65019, -0.21862, 0.045684, -0.0054003, 0.00027558),
    11: (-30.0, -0.3211, -0.031401, 0.24272, -0.16664, 0.054982, -0.0097446, 0.00085688, -2.3426e-05, -1.041e-06),
    12: (-5.8166, -0.26207, 0.19749, -0.10041, 0.031458, -0.0050601, 1.6953e-05, 0.00014022, -2.1816e-05, 1.0908e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.601, 1.116, 1.5352),  # 1
    (83.13, 0.309, None),
    (-2.401, 0.3, 1.6713),
    (-3.964, 0.05, None),
    (2202.048, 0.356, 1.5639),  # 5
    (8007.451, 0.099, None),
    (-2.453, 0.314, 1.6713),
    (-4.595, 0.081, None),
    (2.628, 0.45, 1.5602),
    (-6.633, 0.226, None),  # 10
    (1.985, 0.331, 1.5352),
    (0.851, 0.203, None),
    (INF, 0.21, 1.5168),
    (INF, 0.639, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12265204B2/embodiment-2")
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
