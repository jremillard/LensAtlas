"""Miniature camera lens, 6 elements, 4.32 mm, f/2.18. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.98628, -0.041069, 0.046882, -0.21642, 0.26198, -0.16567, -0.005907, 0.0),
    3: (-19.849, -0.14027, 0.038793, 0.21748, -0.45056, 0.32434, -0.085958, 0.0),
    4: (-1.0, -0.15767, 0.18204, 0.20587, -0.65533, 0.65107, -0.20723, 0.0),
    5: (2.7038, -0.028801, 0.12279, 0.20905, -0.67832, 0.76234, -0.25157, 0.0),
    6: (-18.438, -0.13527, -0.31149, 0.92547, -2.0184, 2.0323, -0.70665, 0.015028),
    7: (1.0, -0.084441, -0.2138, 0.58078, -1.031, 0.93262, -0.34961, 0.039846),
    8: (-4.9382, -0.15243, 0.20345, -0.080682, 0.018006, -0.0075382, 0.00028016, 0.0),
    9: (-1.3152, -0.032689, 0.19516, -0.38299, 0.44027, -0.2516, 0.068177, -0.007084),
    10: (-0.99883, -0.0046294, -0.056021, 0.019968, -0.0019917, 9.0698e-05, -2.6043e-09, 0.0),
    11: (-15.351, -0.052178, -0.040444, 0.027401, -0.0086445, 0.0024376, -0.00045336, 3.3209e-05),
    12: (-89.987, -0.071443, -0.031052, 0.030432, -0.0083744, 0.00104, -5.2418e-05, 3.199e-07),
    13: (-10.477, -0.060206, 0.014028, -0.0016668, -0.00030296, 0.0001332, -1.7383e-05, 8.0729e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.313, None),  # 1
    (1.567, 0.558, 1.557),
    (6.053, 0.05, None),
    (15.659, 0.24, 1.65),
    (5.286, 0.504, None),  # 5
    (19.306, 0.243, 1.544),
    (-169.712, 0.31, None),
    (-1.497, 0.614, 1.544),
    (-1.006, 0.05, None),
    (-6.323, 0.32, 1.65),  # 10
    (-199.708, 0.05, None),
    (3.21, 0.587, 1.535),
    (1.5, 0.6, None),
    (INF, 0.3, 1.517),
    (INF, 0.816, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9019626B2/example-2")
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
