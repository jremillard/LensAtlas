"""Miniature camera lens, 5 elements, 3.84 mm, f/2.1. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.437286, -0.02627057, -0.01105853, -0.01662789, 0.006941113, -0.006162873, 0.0, 0.0),
    3: (0.0, -0.2257789, 0.5248531, -0.9035963, 0.7250968, -0.2303129, 0.0, 0.0),
    4: (0.0, -0.2193977, 0.7164887, -1.084162, 0.5914885, 0.07631372, -0.156358, 0.0),
    5: (-48.48042, -0.1248235, 0.3896261, -0.6075037, 0.4099276, -0.1679003, 0.02660693, 0.0),
    6: (8.714659, -0.2952848, 0.3801777, -1.237578, 2.397695, -2.663415, 1.520509, -0.3388557),
    7: (0.0, -0.2383081, 0.3852884, -0.7601375, 0.9266348, -0.6996166, 0.3017107, -0.05404776),
    8: (18.89818, -0.1414744, 0.483506, -0.6558512, 0.4613604, -0.1790784, 0.03828896, -0.003709118),
    9: (-1.71631, -0.07959182, 0.1887608, -0.2605494, 0.2066037, -0.09171501, 0.02131199, -0.001946429),
    10: (0.0, 0.269744, -0.2391135, 0.07376445, 0.001627236, -0.008765424, 0.002422761, -0.0002065078),
    11: (0.0, 0.3588678, -0.3689691, 0.1915278, -0.06216931, 0.01230582, -0.001331186, 5.975778e-05),
    12: (-0.279031, -0.18701206, 0.04169125, -0.008120134, 0.003164097, -0.0008042506, 9.358626e-05, -4.085893e-06),
    13: (-4.03428, -0.1054381, 0.04272189, -0.01477106, 0.003697161, -0.0005654726, 4.600857e-05, -1.514257e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.1, None),  # 1
    (2.8409, 0.691, 1.544),
    (-17.2158, 0.056, None),
    (44.0765, 0.225, 1.65),
    (6.8936, 0.297, None),  # 5
    (4.5807, 0.331, 1.65),
    (3.5173, 0.175, None),
    (-8.3192, 0.8, 1.535),
    (-1.5627, 0.132, None),
    (INF, 0.33, 1.614),  # 10
    (INF, 0.334, None),
    (2.4548, 0.565, 1.535),
    (1.0682, 0.327, None),
    (INF, 0.21, 1.517),
    (INF, 0.8221, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11215800B2/example-8")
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
