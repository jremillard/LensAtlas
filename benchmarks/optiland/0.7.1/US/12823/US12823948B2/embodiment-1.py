"""Telephoto lens, 6 elements, 20 mm, f/2.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-4.78, 0.00108, 5.18e-05, -7.61e-06, 5.04e-07, 2.36e-08, -5.48e-09, 3.38e-10, -9.19e-12, 8.88e-14),
    7: (0.88, -0.00145, -7.86e-05, -6.52e-05, 3.68e-05, -1.41e-05, 3.2e-06, -4.25e-07, 2.85e-08, -7.28e-10),
    8: (-4.52, 0.0046, -0.0017, 0.000827, -0.000369, 0.000121, -2.53e-05, 3.12e-06, -2.02e-07, 5.28e-09),
    9: (-0.0651, -0.000125, 6.04e-05, 1.16e-05, 2.13e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.12, -0.00562, 0.0024, -0.00158, 0.00109, -0.000518, 0.000156, -2.73e-05, 2.57e-06, -1e-07),
    11: (49.0, 0.000365, 3.41e-05, 1.23e-05, 1.16e-05, -8.39e-07, 0.0, 0.0, 0.0, 0.0),
    12: (75.3, 0.000854, 0.000451, 2.59e-05, -2.61e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-10.5, 0.000151, 0.00143, -0.000193, -1e-05, 3.88e-06, -3.35e-07, 1.39e-08, -2.85e-10, 2.35e-12),
    14: (-0.57, 0.00299, -0.000157, -0.000185, 1.4e-06, 3.58e-06, 1.89e-07, -8.85e-08, 6.28e-09, -1.38e-10),
    15: (0.0, -0.00346, -0.00119, -0.000209, 2.78e-05, -7.81e-07, 0.0, 0.0, 0.0, 0.0),
    16: (8.43, -0.00728, -0.000378, -2e-05, 1.33e-05, -1.27e-06, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (9.37, 1.306, 1.535),
    (15.813, 1.427, None),
    (INF, 3.0, 1.717),
    (INF, 3.0, 1.717),  # 5
    (INF, 2.631, None),
    (4.477, 1.798, 1.535),
    (-19.553, 0.279, None),
    (-14.215, 0.682, 1.614),
    (3.875, 0.538, None),  # 10
    (24.202, 1.792, 1.544),
    (22.906, 0.287, None),
    (26.648, 1.565, 1.66),
    (-6.815, 0.131, None),
    (-132.954, 1.237, 1.639),  # 15
    (9.611, 5.392, None),
    (INF, 0.21, 1.518),
    (INF, 2.309, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12823948B2/embodiment-1")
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
