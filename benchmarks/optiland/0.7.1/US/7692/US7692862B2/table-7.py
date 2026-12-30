"""Zoom lens, 12 elements, 3.41 to 32.69 mm, f/1.85 to 1.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.17  # no value depends on it

POSITIONS = {  # d5, d10, d17, d22, d24
    1: (0.7, 17.57, 5.35, 3.05, 0.99714),
    2: (10.22, 8.05, 3.35, 5.04, 1.00382),
    3: (16.05, 2.22, 4.43, 3.97, 1.00061),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    14: (-3.63468, -0.000129991, 6.49179e-05, -3.6747e-05, 3.27856e-07, 1.83619e-06, 2.28542e-08, -1.33223e-07, 1.68989e-08, 0.0, 0.0),
    16: (-0.85994, 0.0, -2.04379e-05, 0.0, -1.33423e-06, 0.0, -4.35212e-08, 0.0, 2.0577e-09, 0.0, 0.0),
    21: (-6.22345, 5.70608e-05, -1.40452e-05, -3.23014e-06, -5.06969e-07, -8.89029e-08, -1.75413e-08, -3.30966e-09, -5.16958e-10, -4.78013e-11, 6.7501e-12),
    22: (0.16193, 4.71528e-05, 1.66753e-05, 2.1073e-06, 3.41779e-08, -4.0418e-08, -1.15887e-08, -2.34293e-09, -4.18153e-10, -7.05599e-11, -1.14688e-11),
}  # fmt: skip


def rows(d5, d10, d17, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (51.315, 1.15, 1.8466),  # 1
        (22.793, 5.13, 1.62041),
        (-152.801, 0.1, None),
        (20.424, 3.36, 1.7725),
        (61.961, d5, None),  # 5
        (110.377, 0.62, 1.88299),
        (5.934, 2.74, None),
        (-10.1, 0.61, 1.72915),
        (6.679, 2.51, 1.8466),
        (-63.803, d10, None),  # 10
        (INF, 1.18, None),
        (149.998, 1.49, 1.58144),
        (-22.495, 1.05, None),
        (-20.03, 1.1, 1.80348),
        (-352.269, 1.15, None),  # 15
        (7.864, 1.28, 1.51007),
        (12.061, d17, None),
        (29.219, 0.64, 1.8466),
        (10.42, 2.43, 1.48749),
        (-67.15, 0.1, None),  # 20
        (14.339, 3.24, 1.51537),
        (-11.17, d22, None),
        (INF, 14.95, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7692862B2/table-7")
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
