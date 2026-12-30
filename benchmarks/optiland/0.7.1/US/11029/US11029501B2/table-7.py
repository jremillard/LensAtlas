"""Miniature camera lens, 7 elements, 3.95 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1124, -0.0055911, 0.056993, -0.22184, 0.48241, -0.62517, 0.46334, -0.1796, 0.024369, 0.0014495),
    2: (-12.6703, -0.063435, -0.090401, 0.93071, -3.3366, 6.9764, -8.9958, 7.0024, -3.0174, 0.55262),
    4: (-17.5975, -0.13763, 0.24572, -0.85397, 3.8156, -10.458, 17.273, -16.993, 9.1935, -2.1065),
    5: (-1.7765, -0.048742, -0.19081, 2.5148, -11.954, 35.173, -64.942, 73.052, -45.703, 12.214),
    6: (-2.7016, 0.023251, -0.048838, -0.079351, -0.10273, 1.418, -4.0717, 5.5824, -3.8543, 1.1331),
    7: (99.0, 0.0043942, -0.095442, 0.031352, 0.67082, -4.876, 14.057, -20.638, 15.337, -4.5289),
    8: (-99.0, -0.17407, 0.26241, -1.8288, 7.5941, -21.063, 36.953, -39.063, 22.695, -5.5302),
    9: (-89.4048, -0.17192, 0.078399, -0.061871, -0.27147, 0.46371, -0.12667, -0.26332, 0.22955, -0.055038),
    10: (-99.0, -0.12206, -0.0046193, 0.30401, -0.88319, 1.4215, -1.5788, 1.1469, -0.47763, 0.08522),
    11: (-99.0, -0.11471, -0.021695, 0.16498, -0.24888, 0.21787, -0.14256, 0.070661, -0.021617, 0.0028383),
    12: (70.4367, 0.0707, -0.075491, -0.13111, 0.35891, -0.5301, 0.46591, -0.23929, 0.065971, -0.0075239),
    13: (-27.3224, 0.028159, 0.25744, -0.40394, 0.28852, -0.12267, 0.032691, -0.0054518, 0.0005342, -2.3988e-05),
    14: (98.4068, -0.15745, 0.1735, -0.089997, 0.026853, -0.0051141, 0.00064778, -5.3685e-05, 2.6527e-06, -5.9242e-08),
    15: (-7.3121, -0.093938, 0.059791, -0.028644, 0.0092467, -0.0020062, 0.00029246, -2.7871e-05, 1.5705e-06, -3.9248e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.5709, 0.6399, 1.55),  # 1
    (5.711, 0.0895, None),
    (INF, 0.03, None),
    (3.9383, 0.23, 1.67),
    (2.2833, 0.196, None),  # 5
    (9.933, 0.228, 1.55),
    (-22.4229, 0.1013, None),
    (20.6422, 0.168, 1.55),
    (11.1306, 0.25, None),
    (8.1153, 0.2932, 1.67),  # 10
    (7.8476, 0.3857, None),
    (13.8864, 0.5, 1.55),
    (-2.2158, 0.124, None),
    (31.1649, 0.56, 1.54),
    (1.2444, 0.2956, None),  # 15
    (INF, 0.3164, 1.52),
    (INF, 0.35, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11029501B2/table-7")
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
