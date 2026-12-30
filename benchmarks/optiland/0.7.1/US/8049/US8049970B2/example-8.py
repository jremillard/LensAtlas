"""Zoom lens, 8 elements, 6.61 to 31.79 mm, f/3.86 to 6.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d14, d16
    1: (0.99, 12.0, 4.59, 3.48),
    2: (6.71, 6.59, 9.66, 3.09),
    3: (12.32, 1.53, 13.87, 3.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.089, 0.000784324, -2.58647e-05, 4.69773e-07, -3.86741e-09),
    6: (-0.296, 0.000461731, 1.27444e-05, -1.82774e-06, 1.38991e-08),
    10: (-0.166, -0.000427647, 5.55642e-05, 2.56242e-07, 8.50934e-07),
    11: (0.0, 0.00104412, 7.86314e-05, 1.87805e-06, 1.26639e-06),
    15: (-1.49, 5.63156e-05, 6.88079e-06, -2.59002e-07, 4.35421e-09),
}  # fmt: skip


def rows(d4, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (18.475, 0.8, 1.84666),  # 1
        (12.659, 0.32, None),
        (13.341, 3.0, 1.72916),
        (371.472, d4, None),
        (-27.809, 1.04, 1.883),  # 5
        (5.1, 1.59, None),
        (8.182, 2.16, 1.92286),
        (17.957, d8, None),
        (INF, 0.1, None),
        (5.153, 2.14, 1.58313),  # 10
        (-14.137, 0.1, None),
        (13.221, 1.41, 1.6968),
        (-13.221, 0.84, 1.68893),
        (4.132, d14, None),
        (12.698, 2.41, 1.52542),  # 15
        (-41.598, d16, None),
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8049970B2/example-8")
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
