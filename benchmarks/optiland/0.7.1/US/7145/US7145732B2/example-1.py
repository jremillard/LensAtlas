"""Zoom lens, 5 elements, 4.1 to 11.8 mm, f/2.7 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.2  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (10.71, 1.677, 1.214773),
    2: (2.974, 5.691, 1.188346),
    3: (0.5, 9.343, 1.173687),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000623, -5.02e-06, 6.61e-08, 7.46e-10),
    2: (0.0, -0.000392, 5.86e-05, -4.11e-06, 9.23e-08),
    7: (0.0, 0.00711, 0.000201, -0.000294, 3.24e-05),
    8: (0.0, 0.028, -0.00315, 2.27e-05, 1.84e-05),
    9: (0.0, 0.0256, -0.000798, 0.000376, 3.43e-05),
    10: (0.0, 0.00198, -7.44e-05, 4.54e-05, -1.19e-06),
    11: (0.0, 0.00413, -0.000355, 6.8e-05, 1.09e-06),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-26.428, 0.8, 1.53048),  # 1
        (4.604, 1.341, None),
        (6.72, 1.818, 1.5834),
        (14.31, d4, None),
        (INF, 0.0, None),  # 5
        (2.765, 1.499, 1.53048),
        (-5.275, 0.5, None),
        (-2.838, 0.998, 1.5834),
        (36.048, d9, None),
        (9.723, 1.616, 1.53048),  # 10
        (-27.313, 1.895, None),
        (INF, 1.0, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7145732B2/example-1")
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
