"""Miniature camera lens, 6 elements, 5.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.181, 0.009, 0.002, -0.003, 0.032, 0.065, 0.055, -0.02),
    2: (0.501, -0.225, 0.919, -1.919, 2.344, -1.753, 0.749, -0.144),
    3: (22.622, -0.319, 1.386, -2.922, 3.785, -2.975, 1.321, -0.255),
    4: (5.366, -0.215, 0.864, -1.81, 2.868, -2.943, 2.011, -0.615),
    5: (-0.949, -0.306, 0.452, -0.225, 0.015, 0.246, -0.233, 0.054),
    6: (-0.949, -0.306, 0.452, -0.225, 0.015, 0.246, -0.233, 0.054),
    7: (95.868, -0.085, -0.071, 0.154, -0.13, 0.066, -0.015, 0.0),
    8: (-23.337, -0.042, -0.103, 0.172, -0.149, 0.081, -0.024, 0.003),
    9: (-7.429, 0.067, -0.263, 0.274, -0.19, 0.076, -0.014, 0.001),
    10: (61.416, -0.056, -0.058, 0.087, -0.058, 0.019, -0.003, 0.0),
    11: (8.234, -0.446, 0.373, -0.166, 0.043, -0.006, 0.0, 0.0),
    12: (0.596, -0.329, 0.268, -0.157, 0.06, -0.016, 0.002, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.411, 0.755, 1.544),  # 1
    (9.632, 0.05, None),
    (8.218, 0.23, 1.65),
    (2.549, 0.327, None),
    (4.18, 0.23, 1.544),  # 5
    (3.068, 0.588, None),
    (13.7, 0.35, 1.65),
    (-16.606, 0.747, None),
    (-5.039, 0.35, 1.65),
    (-19.171, 0.1, None),  # 10
    (7.63, 0.42, 1.516),
    (3.186, 0.04, None),
    (INF, 0.21, 1.517),
    (INF, 0.695, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10908389B2/example-2")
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
