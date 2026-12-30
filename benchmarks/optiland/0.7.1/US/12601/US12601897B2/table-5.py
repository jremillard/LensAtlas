"""Miniature camera lens, 5 elements, 3.78 mm, f/1.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26
    1: (-0.1289, 0.020836, 0.00088123, -0.0009666, -0.00051659, -0.00024953, -9.3427e-05, -4.4783e-05, -1.2544e-05, -3.4999e-06, 4.3072e-06, 7.7168e-08, 0.0),
    2: (37.3845, -0.082078, 0.0081377, -0.0054284, 0.00047554, -0.00039796, -8.3074e-06, -3.0874e-05, -9.2967e-06, 1.145e-06, 3.7226e-06, 4.6857e-06, 1.1178e-06),
    3: (-30.9415, -0.036902, 0.019294, -0.0045968, 0.0011187, -0.0002866, 6.5837e-06, -6.0585e-06, -3.7736e-06, 5.0756e-06, 3.225e-06, 1.3685e-06, 0.0),
    4: (2.1737, -0.021288, 0.014134, -0.00036709, 0.00071535, 4.6951e-05, 7.9862e-06, 4.8719e-06, -9.8013e-06, 6.2131e-07, -1.1835e-06, 9.3921e-07, 0.0),
    5: (-99.0001, -0.18864, 0.0079165, 0.0065653, 0.0039378, 0.001069, 9.9207e-05, -0.00014484, -8.3652e-05, -3.769e-05, 1.4871e-06, -2.7722e-06, 0.0),
    6: (-99.0, -0.34964, 0.013354, 0.012908, 0.0072041, 0.0024551, 0.00064908, 2.6122e-05, -0.00010934, -6.6606e-05, -2.9422e-05, 4.5805e-06, 0.0),
    7: (-30.6781, -0.41281, 0.001845, 0.0097362, 0.00045648, -0.00058104, 0.00028804, -0.00019961, -0.00044945, -0.00035791, -0.00013767, -2.6681e-05, 0.0),
    8: (0.2097, 0.16983, 0.078763, -0.020446, -0.014443, -0.0024006, 0.0015294, -0.0011914, -0.0013439, -0.00061668, -3.5754e-05, 2.9246e-06, 0.0),
    9: (-21.2848, -1.5841, 0.80514, -0.32938, 0.10114, -0.030462, 0.011906, -0.0046225, 0.00037728, 0.0001913, 9.4372e-05, -0.0003469, 0.0),
    10: (-4.9368, -1.9822, 0.47307, -0.11529, 0.052504, -0.043697, 0.0087038, -0.00027961, 0.0038417, -0.0020615, -0.00056528, -0.00042176, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.5674, 0.6234, 1.55),  # 1
    (7.2556, 0.0662, None),
    (3.9511, 0.2, 1.67),
    (2.3163, 0.5496, None),
    (118.5046, 0.4138, 1.55),  # 5
    (9.6915, 0.26, None),
    (11.9859, 0.7319, 1.55),
    (-2.2999, 0.695, None),
    (1.9822, 0.299, 1.54),
    (0.9065, 0.297, None),  # 10
    (INF, 0.21, 1.52),
    (INF, 0.3498, None),
    (INF, 0.009, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12601897B2/table-5")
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
