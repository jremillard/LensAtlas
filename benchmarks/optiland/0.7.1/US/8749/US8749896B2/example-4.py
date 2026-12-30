"""Miniature camera lens, 6 elements, 4.352 mm, f/2.43. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-0.2668413, -0.01108165, 0.07807764, -0.2729809, 0.5510127, -0.6083109, 0.2867888, 0.04276434, -0.07294547),
    3: (4.880031, 0.005360216, -0.08973871, 0.09960767, -0.1885297, 0.2402367, -0.2437439, 0.143226, -0.05176493),
    4: (0.821319, 0.01035119, -0.3501472, 0.9646485, -2.389931, 3.341059, -2.481882, 0.7710986, -0.01919855),
    5: (-34.12437, 0.06329889, -0.2233952, 1.001421, -2.427533, 3.030765, -1.978755, 0.5979893, -0.05368843),
    6: (0.233412, -0.01066528, -0.05441393, -0.04083719, 0.2392734, -0.2825306, 0.1601016, -0.03731292, 0.001121611),
    7: (48.99056, -0.0956222, 0.596412, -2.185421, 4.374096, -5.257212, 3.770237, -1.534264, 0.2932588),
    8: (0.279337, 0.05903202, 0.03651304, 0.1857173, -0.399042, 0.3651558, -0.1856871, 0.03735904, -1.247793e-06),
    9: (-9.327398, 0.09205111, -0.09153607, -0.135947, 0.3848871, -0.3917143, 0.258309, -0.1035826, 0.01719232),
    10: (1.359134, 0.1203716, -0.1331501, -0.02094695, 0.02166225, -0.002097401, 0.001911541, 0.0004830337, -0.000548026),
    11: (-26.75796, 0.02135379, 0.01084881, -0.0595738, 0.002070296, 0.01354762, -0.001360788, -0.0009113309, 0.000118439),
    12: (-4.323339, 0.00406942, -0.42986, 0.2540773, -0.002945759, -0.03775477, 0.01644838, -0.003837611, 0.0004017754),
    13: (-6.70921, 0.01040346, -0.2101264, 0.1452507, -0.03473247, -0.001020431, 0.002846232, -0.0009146502, 0.0001128361),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.149, None),  # 1
    (1.8408, 0.579, 1.53391),
    (5.1626, 0.262, None),
    (5.5353, 0.35, 1.63351),
    (2.4568, 0.101, None),  # 5
    (4.1761, 0.435, 1.53391),
    (-70.6097, 0.447, None),
    (-2.5854, 0.4, 1.54488),
    (-1.3138, 0.1, None),
    (4.1331, 0.4, 1.63351),  # 10
    (2.0043, 0.622, None),
    (3.2525, 0.487, 1.53391),
    (1.5122, 0.7, None),
    (INF, 0.11, 1.51633),
    (INF, 0.182, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8749896B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
