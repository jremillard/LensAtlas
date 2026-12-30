"""Miniature camera lens, 4 elements, 2.79 mm, f/1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.3025, 0.015643, -0.066412, 0.34933, -1.8155, 4.6126, -6.1251, 2.9083),
    2: (38.3358, -0.022144, -1.0903, 8.58, -40.149, 100.45, -131.13, 69.759),
    4: (30.0204, -0.28882, -2.0277, 14.982, -71.774, 190.34, -263.42, 149.05),
    5: (99.0, -0.18329, -0.34262, 3.1534, -12.086, 23.569, -25.933, 12.223),
    6: (-0.687, 0.3832, 0.11536, -2.0929, 9.2979, -20.23, 19.235, -6.4185),
    7: (-4.6948, -0.8631, 2.275, -4.4435, 5.6282, -4.3352, 1.9913, -0.42489),
    8: (-0.7539, -0.20947, 0.14998, -0.14562, 0.10252, -0.041373, 0.008591, -0.0007124),
    9: (-9.9964, -0.089843, 0.052557, -0.040914, 0.019341, -0.0048819, 0.00054653, -1.7023e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.4382, 0.4401, 1.53),  # 1
    (5.3057, 0.0491, None),
    (INF, 0.5069, None),
    (-4.6833, 0.235, 1.53),
    (-21.3314, 0.2026, None),  # 5
    (-0.9023, 0.4426, 1.62),
    (-0.7002, 0.035, None),
    (1.8453, 0.5176, 1.62),
    (1.1145, 0.5568, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.775, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11112589B2/table-13")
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
