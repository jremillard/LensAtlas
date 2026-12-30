"""Miniature camera lens, 7 elements, 3.591 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-7.451, 0.088636, 0.099238, -0.89704, 1.9336, -2.0187, 0.48648, 0.35248),
    2: (3.3704, 0.0057557, -1.8229, 4.3942, -9.2465, 14.909, -8.6857, -1.3186),
    3: (1.0672, 0.053012, -1.1215, 1.8164, -5.3416, 13.635, -8.7215, -2.7535),
    4: (0.0, -0.054343, -0.13211, -1.0378, 0.67789, 3.1823, -1.5972, -3.2107),
    5: (-0.003445, 0.010355, -0.36404, 1.4342, -5.2393, 6.6969, 5.5172, -13.01),
    6: (2.0812, -0.025217, 0.080354, 0.002664, 0.11764, -0.041488, -0.2061, 0.14006),
    7: (8.0106, -0.09978, 0.14463, -0.16738, 0.094458, -0.052586, 0.0068827, 0.0063847),
    8: (0.0, -0.058129, 0.050164, -0.0094902, 0.0038451, 0.01227, -0.0045547, 0.0010078),
    9: (-2.0948, -0.023864, -0.0017495, -0.00092784, 0.032962, -0.0025795, 0.0013262, -0.0034733),
    10: (-11.47, -0.18642, 0.13978, -0.041057, 0.012833, 0.0002041, 0.00019905, 7.4834e-05),
    11: (1.3911, -0.24086, -0.04919, 0.0, 0.013489, -0.00362, 0.00052526, 0.000748),
    12: (1.9201, 0.027515, -0.21728, 0.18513, -0.084038, 0.021918, -0.0030125, 0.00014962),
    13: (-3.3624, -0.2751, 0.15295, -0.038859, 0.0018345, 0.0012251, -0.00024647, 1.3785e-05),
    14: (-2.9426, -0.20927, 0.12268, -0.048059, 0.012096, -0.0018816, 0.00016031, -5.5392e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.864, 0.6, 1.5445),  # 1
    (3.268, 0.053, None),
    (3.038, 0.283, 1.8052),
    (16.611, 0.239, None),
    (-1.207, 0.21, 1.6713),  # 5
    (-2.638, 0.025, None),
    (3.78, 0.355, 1.5445),
    (-11.327, 0.168, None),
    (-3.043, 0.234, 1.755),
    (-5.266, 0.03, None),  # 10
    (2.132, 0.424, 1.5445),
    (3.173, 0.255, None),
    (1.413, 0.485, 1.5352),
    (1.135, 0.967, None),
    (INF, 0.21, 1.5163),  # 15
    (INF, 0.1, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11460664B2/embodiment-2")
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
