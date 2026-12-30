"""Miniature camera lens, 6 elements, 3.5 mm, f/1.8. Optiland 0.7.1.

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
    1: (0.26281, -0.013927, 0.02242, -0.052493, 0.0326, -0.014905, 0.0, 0.0),
    2: (-7.6515, -0.037992, 0.17184, -0.41667, 0.3267, -0.076501, 0.0, 0.0),
    3: (0.77533, -0.30065, 0.4343, -0.87024, 0.89817, -0.39243, 0.055337, 0.0),
    4: (-2.3308, -0.22454, 0.46638, -0.98511, 1.1421, -0.60353, 0.099966, 0.0),
    5: (1.8119, -0.15142, 0.2332, -0.54715, 0.50075, -0.20803, 0.0, 0.0),
    6: (68.334, -0.044092, -0.014425, 0.035587, -0.17455, 0.18188, -0.10276, 0.027661),
    7: (-68.889, -0.27776, 0.044011, 0.013771, -0.12129, 0.16748, -0.06303, 0.0),
    8: (-9.6937, -0.19129, 0.0027422, 0.16644, -0.33033, 0.3577, -0.17918, 0.032925),
    9: (56.57, 0.0096059, -0.086205, 0.076324, -0.083995, 0.060631, -0.015864, 0.0),
    10: (-1.7405, -0.010541, 0.023564, -0.068394, 0.068723, -0.038279, 0.011399, -0.0013357),
    11: (-29.683, -0.13884, 0.049413, -0.010153, 0.0017506, -0.00024784, 2.2125e-05, -8.6285e-07),
    12: (-4.1385, -0.077834, 0.031677, -0.0088281, 0.0016269, -0.00019312, 1.3196e-05, -3.871e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.812, 0.3, 1.5445),  # 1
    (2.031, 0.082, None),
    (1.914, 0.22, 1.6614),
    (1.635, 0.06, None),
    (1.998, 0.552, 1.5445),  # 5
    (41.327, 0.388, None),
    (-38.746, 0.252, 1.6355),
    (5.751, 0.205, None),
    (-10.985, 1.077, 1.5445),
    (-1.258, 0.376, None),  # 10
    (2.184, 0.427, 1.5352),
    (0.838, 0.555, None),
    (INF, 0.21, 1.5168),
    (INF, 0.297, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11314055B2/embodiment-3")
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
