"""Zoom lens, 15 elements, 22.5 to 215 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d28, d30
    1: (0.899, 21.762, 4.85, 5.0, 29.43856),
    2: (21.119, 9.674, 1.35, 16.149, 50.44252),
    3: (49.282, 0.7, 0.45, 19.987, 60.46103),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    6: (0.0, 7.3951e-06, -3.8618e-08, 8.0394e-10, -9.1685e-12, 6.7985e-14, -2.5355e-16, 3.7459e-19),
    25: (0.0, -7.0682e-06, -1.4312e-08, -8.4007e-09, -1.0069e-11, 8.4118e-13, 2.1686e-14, -2.7577e-16),
    26: (0.0, 6.581e-05, 2.9695e-07, -1.1289e-08, -3.2099e-11, 2.2579e-12, 1.7298e-14, -3.6261e-16),
}  # fmt: skip


def rows(d5, d13, d20, d28, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (111.532, 1.8, 1.834),  # 1
        (53.939, 6.3, 1.4931),
        (-459.002, 0.1, None),
        (49.474, 5.34, 1.4931),
        (389.658, d5, None),  # 5
        (81.484, 1.0, 1.6172),
        (15.452, 6.63, None),
        (-36.078, 1.0, 1.7545),
        (54.875, 0.1, None),
        (28.648, 3.51, 1.75),  # 10
        (-36.737, 1.12, None),
        (-21.151, 1.0, 1.7545),
        (184.647, d13, None),
        (INF, 0.1, None),
        (21.71, 3.18, 1.48749),  # 15
        (-49.288, 0.1, None),
        (20.752, 3.24, 1.48749),
        (-103.029, 1.64, None),
        (-30.657, 1.0, 1.80741),
        (52.901, d20, None),  # 20
        (22.63, 3.66, 1.50378),
        (-32.955, 0.1, None),
        (-59.941, 2.41, 1.7985),
        (-29.499, 0.27, None),
        (-82.492, 1.0, 1.77551),  # 25
        (27.975, 0.1, None),
        (13.222, 1.0, 1.48749),
        (12.872, d28, None),
        (25.688, 1.51, 1.7545),
        (30.013, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5973854A/embodiment-2")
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
