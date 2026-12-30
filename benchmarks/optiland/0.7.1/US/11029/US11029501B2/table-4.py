"""Miniature camera lens, 7 elements, 3.8 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1748, -0.01393, 0.12714, -0.51925, 1.2275, -1.8043, 1.6424, -0.90159, 0.26848, -0.033011),
    2: (-20.6308, -0.056505, -0.17634, 1.3081, -4.2093, 7.9293, -9.1646, 6.3562, -2.4237, 0.39005),
    3: (-17.0411, -0.16659, 0.41678, -1.5096, 5.4679, -12.747, 18.307, -15.731, 7.4238, -1.4767),
    4: (-1.8014, -0.038892, -0.52915, 5.7519, -28.088, 83.374, -154.13, 172.97, -107.77, 28.618),
    5: (-53.0223, 0.0038886, 0.19758, -2.2826, 10.874, -31.706, 57.209, -62.577, 38.013, -9.8046),
    6: (-99.0, -0.038996, 0.086322, -1.1008, 5.5385, -17.73, 34.625, -40.406, 25.925, -6.9715),
    7: (-99.0, -0.20249, 0.40417, -2.3143, 8.585, -21.305, 34.109, -34.337, 19.915, -5.0068),
    8: (99.0, -0.22043, 0.034174, 0.6811, -3.4629, 8.7129, -13.417, 12.462, -6.3563, 1.3696),
    9: (-97.1258, -0.14656, -0.088763, 0.42818, -0.68469, 0.70294, -0.65986, 0.48562, -0.212, 0.040018),
    10: (-88.7461, -0.092762, -0.17742, 0.42695, -0.47926, 0.37452, -0.25014, 0.12912, -0.038932, 0.0048109),
    11: (53.6722, 0.13903, -0.17691, 0.066168, -0.045795, 0.035943, -0.013582, 6.3155e-05, 0.001366, -0.00025829),
    12: (-28.1217, 0.081625, 0.24137, -0.46845, 0.38114, -0.18008, 0.052536, -0.0093893, 0.00094866, -4.1631e-05),
    13: (93.9446, -0.1135, 0.05642, 0.01949, -0.024697, 0.0088729, -0.001648, 0.00017235, -9.6759e-06, 2.2795e-07),
    14: (-7.0783, -0.08643, 0.040138, -0.01219, 0.0011359, 0.00049128, -0.00018384, 2.6278e-05, -1.7702e-06, 4.6443e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.5657, 0.6416, 1.55),  # 1
    (5.711, 0.1129, None),
    (5.1765, 0.23, 1.67),
    (2.6595, 0.196, None),
    (5.2988, 0.2376, 1.59),  # 5
    (14.2581, 0.1447, None),
    (99.0, 0.1738, 1.55),
    (37.7235, 0.2, None),
    (5.2969, 0.2456, 1.67),
    (5.1082, 0.35, None),  # 10
    (12.7331, 0.5, 1.55),
    (-2.204, 0.146, None),
    (30.4803, 0.56, 1.54),
    (1.2564, 0.2834, None),
    (INF, 0.3164, 1.52),  # 15
    (INF, 0.35, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11029501B2/table-4")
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
