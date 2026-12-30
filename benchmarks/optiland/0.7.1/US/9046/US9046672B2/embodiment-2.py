"""Miniature camera lens, 6 elements, 4.28 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.085, -0.0361, 0.00533, 0.00632),
    3: (0.0, -0.0357, 0.00873, -0.0241, 0.0235),
    4: (0.0, 0.0442, 0.0127, -0.031, -0.0144),
    5: (0.0, -0.0424, -0.02, 0.0105, -0.0116),
    6: (0.0, -0.114, 0.0237, 0.0197, 0.00428),
    7: (0.0, -0.0893, 0.0104, -0.00413, -0.00142),
    8: (0.0, -0.0228, -0.00335, 0.0252, -0.00785),
    9: (0.0, -0.134, 0.0855, -0.00749, 0.00226),
    10: (0.0, -0.138, 0.0511, -0.0206, 0.00373),
    11: (0.0, 0.121, -0.0742, 0.0216, -0.0016),
    12: (0.0, 0.0973, -0.105, 0.0425, -0.00573),
    13: (0.0, -0.0813, 0.00891, -0.000178, -8.58e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (4.993, 0.421, 1.553),
    (-4.538, 0.05, None),
    (-362.542, 0.634, 1.544),
    (-2.196, 0.05, None),  # 5
    (-4.304, 0.3, 1.615),
    (8.241, 0.503, None),
    (-1.803, 0.523, 1.606),
    (-3.616, 0.166, None),
    (5.827, 0.837, 1.544),  # 10
    (-1.782, 0.516, None),
    (-2.055, 0.3, 1.519),
    (2.814, 0.3, None),
    (INF, 0.3, 1.516),
    (INF, 0.6, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9046672B2/embodiment-2")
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
