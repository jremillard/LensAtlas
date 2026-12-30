"""Camera lens, 4 elements, 4.106 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    2: (-11.2, 0.0, 0.212, 0.0, -0.252, 0.0, 0.221, 0.0, -0.0989, 0.0),
    3: (9.49, 0.0, 0.0513, 0.0, -0.0863, 0.0, 0.0951, 0.0, -0.0408, 0.0),
    4: (0.0, 0.0175, 0.0355, 0.00914, -0.0421, -0.0326, 0.0992, 0.0162, -0.0389, 0.0),
    5: (1.36, 0.0103, 0.0246, 0.0286, -0.0153, -0.00977, 0.0353, -0.0275, 0.0222, 0.0),
    6: (1.94, 0.037, 0.0815, -0.133, 0.025, -0.0162, 0.0238, 0.00509, -0.00884, 0.0),
    7: (-0.177, -0.0228, -0.0538, 0.17, -0.137, 0.0347, -0.0149, 0.0149, 0.00501, -0.00428),
    8: (-4.66, -0.167, -0.215, 0.113, 0.0144, 0.00884, -0.0041, -0.00292, -9.4e-05, 0.000347),
    9: (-3.21, -0.105, -0.113, 0.127, -0.0314, -0.00524, 0.00117, 0.00091, -0.000205, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.16, None),  # 1
    (1.835, 0.763, 1.535),
    (-5.223, 0.03, None),
    (-8.082, 0.43, 1.614),
    (4.013, 0.931, None),  # 5
    (-5.185, 0.894, 1.535),
    (-1.849, 0.1, None),
    (1.599, 0.65, 1.535),
    (0.772, 0.382, None),
    (INF, 0.1, 1.518),  # 10
    (INF, 0.7, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8498064B2/embodiment-9")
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
