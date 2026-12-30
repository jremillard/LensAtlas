"""Miniature camera lens, 6 elements, 5.51 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.197811, -0.000698272, -0.00855217, 0.0121652, -0.0165263, 0.00988918, -0.00342223),
    3: (-1.0, -0.0466339, 0.0443957, -0.0134393, -0.0259747, 0.0231452, -0.00674126),
    4: (50.0, -0.091319, 0.135677, -0.0748983, -0.00230708, 0.0236024, -0.00732693),
    5: (-48.1644, -0.032605, 0.0845741, -0.0530331, 0.0142887, 0.00363139, -0.00106009),
    6: (-1.0, -0.0824418, -0.00325886, -0.00107281, 0.00492893, -0.00580182, 0.001923),
    7: (-1.0, -0.0469286, -0.0111284, 0.00187339, 0.000908524, -0.000431597, -1.07888e-05),
    8: (-1.78865, 0.157954, -0.184976, 0.121933, -0.0587519, 0.0166906, -0.00203427),
    9: (-0.495775, 0.0750053, -0.0578709, 0.033275, -0.01516, 0.0038379, -0.000339874),
    10: (-8.14364, -0.0817911, 0.0416204, -0.0141084, 0.00204977, -0.000137787, 2.56969e-06),
    11: (-7.94914, -0.0292034, 0.00410224, 0.00631461, -0.003306, 0.000596212, -3.81295e-05),
    12: (-2.38632, -0.0416688, 0.00927473, -0.000715165, 1.17871e-06, 3.07797e-06, -1.53202e-07),
    13: (-8.7979, -0.0301336, 0.00589269, -0.000896223, 7.78846e-05, -3.54179e-06, 6.30234e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.295, None),  # 1
    (2.115097, 0.744, 1.535),
    (-60.890881, 0.11, None),
    (-66.519328, 0.25, 1.64),
    (5.826338, 0.739, None),  # 5
    (100.813363, 0.625, 1.543),
    (64.3915, 0.528, None),
    (-1.339418, 0.28, 1.607),
    (-1.900346, 0.05, None),
    (5.7637, 0.75, 1.544),  # 10
    (-1.911648, 0.359, None),
    (-11.081024, 0.58, 1.544),
    (1.838177, 0.7, None),
    (INF, 0.3, 1.517),
    (INF, 0.62, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8514499B2/embodiment-6")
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
