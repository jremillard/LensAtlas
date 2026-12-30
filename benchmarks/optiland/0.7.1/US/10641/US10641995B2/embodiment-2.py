"""Miniature camera lens, 6 elements, 3.705 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.60163, -0.028995154, -0.01043708, -0.011892808, 0.030115208, 0.002010298, -0.004901857, -0.0104),
    2: (4.2216, -0.016076209, -0.064151593, 0.043033453, 0.015864853, -0.024522037, -0.032120543, 0.007924706),
    3: (6.9194, 0.007190202, -0.055326519, -0.041840881, 0.020906941, -0.01006856, 0.01030812, -0.065152251),
    4: (-844.14, -0.064064932, 0.022978959, -0.13319502, 0.05899504, 0.009249691, -0.014084563, 0.000563),
    5: (-9.38, -0.14886841, 0.031041985, -0.025324351, -0.03244486, 0.084204415, -0.033413801, 0.001044876),
    6: (-10.276, -0.02020236, 0.035404505, -0.13480449, 0.20276398, -0.12299447, 0.033452626, -0.004205375),
    7: (-36.267, 0.008027473, -0.012715316, 0.067352467, -0.055904946, -0.002713083, 0.024789631, -0.00906),
    8: (734.03, -0.019734826, -0.081368957, 0.12501153, -0.096983265, 0.042805321, -0.006488875, -0.000258),
    9: (-78.339, 0.14742664, -0.29512786, 0.39482505, -0.43867585, 0.3048878, -0.116, 0.017907436),
    10: (-2.7296, -0.095221727, 0.21070371, -0.26284958, 0.1743243, -0.065234599, 0.012688444, -0.000979),
    11: (-12.125, -0.095221727, 0.030865793, -0.00319606, 4.90822e-05, 4.14474e-05, 1.39163e-06, -1.01e-06),
    12: (-7.1092, -0.13699984, 0.015882362, -0.00268205, 0.000184, 2.87e-06, -6.17e-07, -1.41e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.521, 0.259, 1.5421),  # 1
    (3.357, 0.071, None),
    (3.075, 0.656, 1.5506),
    (27.981, 0.066, None),
    (3.765, 0.242, 1.6062),  # 5
    (2.452, 0.179, None),
    (5.961, 0.553, 1.5173),
    (-42.267, 0.531, None),
    (-3.775, 0.459, 2.012),
    (-6.35, 0.093, None),  # 10
    (1.656, 0.926, 2.0931),
    (1.348012, 0.497, None),
    (INF, 0.21, 1.5168),
    (INF, 0.491, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10641995B2/embodiment-2")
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
