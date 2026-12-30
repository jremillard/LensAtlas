"""Miniature camera lens, 5 elements, 5.56 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0862, 0.002729, -0.023524, 0.077463, -0.14223, 0.12039, -0.00061759, -0.08556, 0.064124, -0.015825),
    2: (-99.0, -0.095928, 0.51921, -1.4611, 2.9001, -4.0019, 3.6383, -2.0282, 0.60573, -0.069391),
    4: (12.8084, -0.26657, 0.81191, -1.7266, 2.4275, -1.4001, -2.0052, 4.845, -3.9243, 1.1834),
    5: (-0.2632, -0.19622, 1.4733, -11.164, 77.842, -353.3, 1013.0, -1767.6, 1714.2, -707.68),
    6: (-56.9982, 0.15881, -0.89899, 12.631, -91.34, 406.25, -1137.5, 1953.4, -1880.6, 778.02),
    7: (-99.0, 0.16386, 1.0113, -10.338, 67.525, -275.52, 700.96, -1081.4, 924.8, -336.16),
    8: (-1.1455, 0.086654, -0.40502, 0.90661, -1.4108, 1.3105, -0.69698, 0.18156, -0.0069644, -0.0041318),
    9: (-1.9226, 0.26348, -0.81129, 1.1841, -1.1208, 0.6574, -0.22339, 0.03764, -0.0013217, -0.00026811),
    10: (-0.1848, 0.030139, -0.4337, 0.86471, -0.86615, 0.53891, -0.21332, 0.051913, -0.0070607, 0.00041003),
    11: (-99.0, -0.33601, 0.43702, -0.44737, 0.37817, -0.22474, 0.085307, -0.019601, 0.0024876, -0.00013418),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.3849, 0.8965, 1.55),  # 1
    (-18.288, 0.05, None),
    (INF, 0.05, None),
    (4.2124, 0.29, 1.67),
    (1.5215, 0.3637, None),  # 5
    (-7.9544, 0.29, 1.55),
    (56.7679, 1.0852, None),
    (-3.6307, 0.6296, 1.65),
    (-2.072, 0.0713, None),
    (-2.122, 0.33, 1.54),  # 10
    (-200.0, 0.2739, None),
    (INF, 0.21, 1.52),
    (INF, 0.4087, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11029495B2/table-7")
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
