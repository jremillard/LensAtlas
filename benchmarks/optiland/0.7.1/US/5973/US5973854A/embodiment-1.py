"""Zoom lens, 15 elements, 22.5 to 215 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d28, d30
    1: (0.899, 22.318, 4.85, 5.0, 29.473887),
    2: (20.582, 10.118, 1.282, 16.33, 50.465677),
    3: (50.854, 0.7, 0.097, 10.897, 60.463968),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    6: (0.0, 6.766e-06, -3.8916e-08, 8.0677e-10, -9.0846e-12, 6.6876e-14, -2.5054e-16, 3.7459e-19),
    25: (0.0, -7.0854e-06, -1.4836e-08, -8.3912e-09, -9.7479e-12, 8.5091e-13, 2.1704e-14, -2.7577e-16),
    26: (0.0, 6.57e-05, 2.9621e-07, -1.1288e-08, -3.1721e-11, 2.2661e-12, 1.7391e-14, -3.6261e-16),
}  # fmt: skip


def rows(d5, d13, d20, d28, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (112.21, 1.8, 1.834),  # 1
        (52.805, 6.3, 1.4931),
        (-477.101, 0.1, None),
        (48.573, 5.34, 1.4931),
        (399.715, d5, None),  # 5
        (81.522, 1.0, 1.6172),
        (15.45, 6.63, None),
        (-36.156, 1.0, 1.7545),
        (53.164, 0.1, None),
        (28.759, 3.51, 1.75),  # 10
        (-35.866, 1.12, None),
        (-21.249, 1.0, 1.7545),
        (177.471, d13, None),
        (INF, 0.1, None),
        (21.882, 3.18, 1.48749),  # 15
        (-49.561, 0.1, None),
        (20.637, 3.24, 1.48749),
        (-93.046, 1.64, None),
        (-30.313, 1.0, 1.80741),
        (51.204, d20, None),  # 20
        (22.596, 3.66, 1.50378),
        (-32.66, 0.1, None),
        (-62.642, 2.41, 1.7985),
        (-29.155, 0.27, None),
        (-77.59, 1.0, 1.77551),  # 25
        (28.487, 0.1, None),
        (13.35, 1.0, 1.48749),
        (12.791, d28, None),
        (22.703, 1.51, 1.7545),
        (24.86, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5973854A/embodiment-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
