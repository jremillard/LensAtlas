"""Zoom lens, 7 elements, 8.01 to 23.21 mm, f/1.84 to 3.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (18.51, 7.22, 1.35, 2.03),
    2: (7.09, 12.0, 3.07, 1.09),
    3: (1.6, 23.05, 2.29, 0.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.37307e-05, -9.72817e-07, 4.31496e-08, -4.1146e-10, 0.0),
    2: (-0.674, -0.000176528, -1.06503e-06, 4.02343e-08, 2.29184e-10, -1.01966e-11),
    6: (-0.21, -0.00012113, -8.55663e-07, -3.16534e-08, 1.27827e-09, 0.0),
    7: (0.0, 0.000109439, -8.89418e-07, 7.17937e-09, 8.91942e-10, 0.0),
    12: (0.0, -8.69778e-05, 8.22798e-06, -3.15609e-07, 4.7002e-09, 0.0),
    13: (0.0, -0.000746044, 2.71091e-05, -7.30692e-07, 9.34974e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-32.705, 0.85, 1.7432),  # 1
        (8.879, 2.38, None),
        (21.569, 2.3, 2.0033),
        (202364.298, d4, None),
        (INF, 0.0, None),  # 5
        (8.22, 2.8, 1.59201),
        (-47.063, 0.1, None),
        (9.799, 2.4, 1.883),
        (-111.185, 0.53, 1.76182),
        (4.926, d10, None),  # 10
        (25.699, 2.3, 1.52542),
        (-22.867, d12, None),
        (-34.483, 0.8, 1.52542),
        (-21.613, d14, None),
        (INF, 0.74, 1.54771),  # 15
        (INF, 0.2, None),
        (INF, 0.5, 1.51633),
        (INF, 1.0, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7474472B2/example-4")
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
