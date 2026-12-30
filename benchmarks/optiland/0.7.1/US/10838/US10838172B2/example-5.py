"""Miniature camera lens, 6 elements, 6.75 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.011, 0.00407, -0.00192, 0.0153, -0.014, 0.00676, 0.0, 0.0),
    2: (0.0, 0.0616, -0.0621, 0.104, -0.072, 0.0176, 0.000468, 0.0),
    3: (59.4, 0.0366, -0.034, 0.103, -0.0966, 0.038, -0.00189, 0.0),
    4: (-0.095, 0.0346, -0.0163, 0.463, -1.5, 2.85, -2.81, 1.19),
    5: (0.661, -0.237, -0.242, 1.85, -4.95, 6.79, -4.62, 1.23),
    6: (-9.4, -0.25, 0.353, -0.496, 0.484, -0.228, 0.0398, 0.0),
    7: (5.47, -2.17e-05, 1.55e-06, 1.13e-07, 3.03e-08, 5.04e-09, 1.44e-09, 0.0),
    8: (6.72, 0.00602, 0.000551, -7.04e-05, -6.45e-05, -9.71e-07, -1.16e-05, 0.0),
    9: (-15.1, -0.0304, -0.00197, 6.4e-06, 1.28e-05, 7.98e-06, 2.17e-06, 0.0),
    10: (17.7, -0.0163, -0.000371, -0.00154, 0.000181, 7.14e-06, -4.36e-06, 0.0),
    11: (-63.1, -0.0764, 0.0625, -0.0285, 0.00754, -0.00115, 9.51e-05, -3.37e-06),
    12: (-1.29e+26, -0.135, 0.0768, -0.0234, 0.00393, -0.000325, 1.01e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.453, 0.823, 1.547),  # 1
    (24.973, 0.031, None),
    (12.765, 0.2, 1.658),
    (2.754, 1.384, None),
    (-21.5, 0.2, 1.547),  # 5
    (5.347, 0.787, None),
    (-5.006, 0.25, 1.547),
    (-5.273, 0.385, None),
    (-4.68, 0.3, 1.547),
    (17.873, 0.03, None),  # 10
    (12.618, 0.68, 1.658),
    (174.451, 0.03, None),
    (INF, 0.11, 1.517),
    (INF, 0.503, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10838172B2/example-5")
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
