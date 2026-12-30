"""Zoom lens, 5 elements, 8.79 to 16.26 mm, f/3.3 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.44  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (12.277, 9.413, 0.0001777842),
    2: (6.782, 11.687, 4.263872e-06),
    3: (2.74, 14.781, 8.336492e-05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5.45916, 0.000110676, -1.51234e-06, 1.02278e-07, -1.45462e-09),
    6: (-0.434145, -0.000174707, -1.38158e-05, 1.76621e-06, -3.27037e-08),
    7: (-0.003517, 0.00046839, -7.31844e-06, 8.49719e-07, 2.30317e-08),
    10: (-1.0000001, -0.000153659, -1.2561e-05, -9.1039e-07, 7.27414e-08),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (61.2065, 1.7, 1.8061),  # 1
        (6.0911, 1.83026, None),
        (8.1156, 2.05936, 1.80519),
        (14.9727, d4, None),
        (INF, 0.8, None),  # 5
        (5.6106, 2.2547, 1.6935),
        (-21.3192, 0.38539, None),
        (15.6223, 0.65, 1.84667),
        (5.0857, 3.625, None),
        (25.6295, 1.5, 1.56865),  # 10
        (-72.4521, d11, None),
        (INF, 1.51, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6654180B2/embodiment-2")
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
