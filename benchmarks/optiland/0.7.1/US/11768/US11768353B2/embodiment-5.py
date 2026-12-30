"""Miniature camera lens, 4 elements, 2.79 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.057142, 0.22909, -4.1095, 32.84, -160.24, 477.71, -852.06, 834.04, -344.52),
    3: (0.0, -0.18474, -0.25931, 3.7828, -31.822, 152.2, -432.05, 722.89, -658.97, 252.42),
    4: (0.0, -0.35086, 0.39545, -2.0987, 12.862, -41.886, 90.739, -129.73, 109.07, -40.391),
    5: (15.7888, -0.32419, 1.8039, -15.36, 87.097, -308.5, 694.04, -960.33, 743.78, -246.46),
    6: (10.8791, -0.04287, 0.94022, -7.1528, 25.552, -54.857, 73.003, -58.221, 25.23, -4.5555),
    7: (-1.0, 0.7815, -2.6179, 7.3749, -16.133, 25.37, -27.134, 18.589, -7.2857, 1.2299),
    8: (0.0, -0.49189, 0.28425, 0.01295, -0.11932, 0.080449, -0.020241, -0.0024668, 0.0022462, -0.00031417),
    9: (-4.4936, -0.26388, 0.26529, -0.21286, 0.12712, -0.053728, 0.015045, -0.0025451, 0.00022065, -6.4463e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.081, None),  # 1
    (1.6131, 0.5995, 1.55),
    (350.0, 0.2652, None),
    (98.8033, 0.2443, 1.67),
    (4.0305, 0.3151, None),  # 5
    (-5.404, 0.7222, 1.55),
    (-0.7468, 0.03, None),
    (2.6302, 0.4028, 1.55),
    (0.6135, 0.5664, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.3944, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11768353B2/embodiment-5")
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
