"""Miniature camera lens, 6 elements, 6.31 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-3.2011, 0.069616, -0.047527, 0.11776, -0.21233, 0.24402, -0.17511, 0.07606, -0.018301, 0.0018654),
    2: (-99.0, -0.41451, 1.6098, -3.4885, 5.0071, -4.8738, 3.1695, -1.312, 0.31065, -0.03182),
    3: (44.6745, -0.41652, 1.5846, -3.478, 5.0019, -4.8728, 3.192, -1.3417, 0.32498, -0.034265),
    4: (50.0, 0.010147, 0.34711, -1.1913, 1.9378, -1.9083, 1.2466, -0.54318, 0.14337, -0.017152),
    6: (-97.4772, 0.34949, -0.28231, -0.40676, 1.6344, -2.5877, 2.6783, -1.8294, 0.73166, -0.12792),
    7: (-99.0, 0.37345, -0.59242, 0.064086, 2.2775, -6.5783, 10.343, -9.6829, 5.0425, -1.1276),
    8: (-99.0, -0.049246, -0.39916, 1.163, -3.1019, 5.9355, -7.1203, 5.0641, -1.9165, 0.27677),
    9: (19.4485, -0.047571, -0.21259, 0.75575, -2.0767, 4.2796, -5.6061, 4.431, -1.9227, 0.34814),
    10: (-16.6663, -0.098254, 0.042103, -0.065044, -0.020367, 0.12091, -0.12384, 0.062073, -0.01553, 0.001538),
    11: (-2.9279, -0.11389, 0.12496, -0.18383, 0.15918, -0.085177, 0.027547, -0.0048004, 0.00029629, 1.2332e-05),
    12: (31.2863, -0.096367, 0.076964, -0.044469, 0.018253, -0.0059595, 0.0017486, -0.00039288, 5.1945e-05, -2.9065e-06),
    13: (-99.0, -0.09598, 0.049461, -0.02769, 0.012619, -0.0040244, 0.00083915, -9.7609e-05, 4.3862e-06, 3.9502e-08),
    14: (64.2, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.787, 1.0531, 1.55),  # 1
    (-66.6667, 0.0301, None),
    (35.4319, 0.33, 1.68),
    (73.9938, 0.1332, None),
    (INF, 0.0509, None),  # 5
    (-4.365, 0.279, 1.55),
    (33.0431, 0.3681, None),
    (14.111, 0.279, 1.68),
    (5.1137, 0.9232, None),
    (15.0485, 0.279, 1.55),  # 10
    (3.6347, 0.4434, None),
    (17.7927, 0.6275, 1.68),
    (13.8913, 0.2715, None),
    (INF, 0.21, None),
    (INF, 0.5017, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12044827B2/example-8")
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
