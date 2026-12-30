"""Miniature camera lens, 5 elements, 4.428 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.963101393, 0.041325089, 0.077959667, -0.31320039, 0.73615786, -1.2805754, 1.0422927, -0.40402215),
    3: (-24.337736, -0.070438383, 0.12689897, -0.016510709, -0.33618937, -0.3171041, 1.2488311, -0.78867528),
    4: (0.451218, 0.10524624, 0.2795974, -0.12882128, -0.69518976, 0.8855114, 0.33513814, -0.59764108),
    5: (2.1182039, 0.20460167, 0.9378871, -3.108352, 11.989263, -27.274104, 41.138655, -26.221811),
    6: (-0.299991, -0.17148265, 0.29051562, -0.052650666, 1.2799215, -0.60805643, -6.5701417, 10.955959),
    7: (-0.64529186, -0.19176138, 0.17502659, -0.34890662, 0.86734211, -1.2626762, 0.87271985, -0.12234385),
    8: (-3.360297, -0.072840681, -0.84242604, 2.9509268, -8.6810396, 13.687948, -11.500705, 3.7304276),
    9: (-2.8311731, -0.2669946, 0.09112604, -0.10539776, 0.012739701, -0.074356044, 0.064549028, -0.012957543),
    10: (-0.89955412, -0.79144306, 0.71344844, -0.29852745, 0.053475537, 0.0015902396, -0.0019540075, 0.0001712232),
    11: (-11.909351, -0.33970419, 0.29895759, -0.15487925, 0.050278107, -0.0097894164, 0.0010056192, -4.1181094e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.278, None),  # 1
    (1.17174, 0.557, 1.54488),
    (101.21828, 0.101, None),
    (-8.52605, 0.334, 1.63351),
    (3.10246, 0.243, None),  # 5
    (253.1253, 0.354, 1.54488),
    (7.08468, 0.35, None),
    (-4.62732, 0.427, 1.63351),
    (-2.28837, 0.246, None),
    (2.81503, 0.351, 1.63351),  # 10
    (1.4594, 0.5, None),
    (INF, 0.3, 1.51633),
    (INF, 0.726, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9279957B2/example-10")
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
