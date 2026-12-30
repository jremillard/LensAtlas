"""Miniature camera lens, 6 elements, 4.212 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.48413, -0.01515475, 0.007394123, -0.011771456, 0.013238177, -0.009904766, 0.003141958, -0.000305225),
    2: (0.37096, -0.023478444, -0.001219382, 0.006496762, -0.001825514, -0.011606949, 0.007278084, -0.001455497),
    3: (-7.0484, 0.001877175, -0.040598309, 0.003531771, 0.036022197, -0.072919515, 0.032815144, -0.002799631),
    4: (10.932, -0.054176923, -0.033830404, -0.043786471, 0.060758184, -0.067852268, 0.028190006, -0.001188977),
    5: (-2.0925e+16, -0.080986706, -0.042116462, -0.062539023, -0.008074844, 0.027710891, 0.003788293, -0.002018644),
    6: (-203660000.0, -0.05415279, 0.045441919, -0.1444599, 0.15287403, -0.086640252, 0.02117805, -0.0002034),
    7: (3.0549, -0.049447556, 0.052898474, 0.075535078, -0.055646583, -0.011697609, 0.020743212, -0.004512136),
    8: (-0.36993, 0.015579085, -0.038108159, 0.060094843, -0.034659578, 0.015927939, -0.002368972, 8.92185e-07),
    9: (-8.9858, 0.01983943, -0.19989219, 0.36929236, -0.43814227, 0.30366291, -0.11056702, 0.016242628),
    10: (-25.522, -0.17470182, 0.24860904, -0.26065052, 0.17144011, -0.063676299, 0.0123, -0.000977),
    11: (-11.315, -0.17470182, 0.031010766, -0.002221729, -0.000276466, 1.4e-05, 7.63e-06, -7.06e-07),
    12: (-4.4648, -0.10569442, 0.016450877, -0.002995056, 0.000319567, -1.72e-05, 3.94e-07, -7.11e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.845, 0.349, 1.7535),  # 1
    (2.253, 0.206, None),
    (2.706, 0.443, 1.514),
    (5.638, 0.302, None),
    (-1033.508, 0.253, 1.6716),  # 5
    (-192.068, 0.25, None),
    (-2.785, 0.492, 1.701),
    (-1.527, 0.073, None),
    (-1.807, 0.25, 1.614),
    (-10.331, 0.237, None),  # 10
    (1.63, 0.976, 1.4983),
    (1.909, 0.722, None),
    (INF, 0.21, 1.5168),
    (INF, 0.707, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10554911B2/embodiment-1")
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
