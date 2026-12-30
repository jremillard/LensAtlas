"""Zoom lens, 9 elements, 7.13 to 20.77 mm, f/2.06 to 2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.36  # no value depends on it

POSITIONS = {  # d2, d8, d15, d17, d19
    1: (0.6, 25.12, 5.34, 2.69, 1.994196),
    2: (2.2, 20.39, 5.5, 3.23, 1.988554),
    3: (6.77, 11.16, 6.37, 4.64, 1.994357),
    4: (14.0, 4.28, 8.37, 6.06, 1.996595),
    5: (14.75, 3.04, 9.61, 6.35, 1.990118),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.84152, -0.00028092, -7.7773e-06, 1.9751e-07, -7.0795e-09),
    16: (1.4442, -5.9997e-05, 2.5283e-07, -7.0858e-09, 4.03e-11),
}  # fmt: skip


def rows(d2, d8, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (32.737, 3.86, 1.51633),  # 1
        (1134.099, d2, None),
        (39.495, 1.1, 1.7495),
        (11.102, 4.41, None),
        (-99.295, 1.0, 1.6935),  # 5
        (12.887, 1.63, None),
        (15.076, 2.61, 1.84666),
        (49.357, d8, None),
        (INF, 1.4, None),
        (9.538, 3.8, 1.883),  # 10
        (159.782, 0.2, None),
        (11.185, 2.16, 1.7433),
        (-20.293, 0.5, 1.84666),
        (6.149, 1.2, None),
        (INF, d15, None),  # 15
        (17.351, 2.0, 1.8061),
        (-100.186, d17, None),
        (INF, 3.39, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6633437B1/example-4")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
