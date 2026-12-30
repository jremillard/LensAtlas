"""Zoom lens, 8 elements, 5.93 to 45.22 mm, f/2.83 to 4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d8, d10, d15, d17
    1: (1.05, 23.52, 7.4, 4.76, 5.39),
    2: (14.21, 10.36, 1.09, 10.32, 6.14),
    3: (23.57, 0.99, 0.8, 12.87, 3.88),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.16293e-05, 0.0, 0.0, 0.0),
    5: (0.0, 0.000218771, -2.54903e-06, 1.67156e-09, 1.33293e-10),
    6: (0.0, -0.000173246, -1.88427e-06, -1.0322e-07, -1.46082e-09),
    11: (0.0, -2.1085e-05, 2.70967e-07, -2.81874e-08, 1.84433e-10),
    12: (0.0, 7.56637e-05, 1.10687e-08, -2.81308e-08, 2.48539e-10),
    16: (0.0, -0.000112645, -2.80056e-06, 1.50577e-07, 1.84171e-09),
}  # fmt: skip


def rows(d4, d8, d10, d15, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (102.112, 1.45, 1.92286),  # 1
        (37.564, 0.1, None),
        (22.459, 4.0, 1.7433),
        (-122.386, d4, None),
        (-30.875, 1.0, 1.8061),  # 5
        (7.108, 3.0, None),
        (16.733, 2.35, 1.92286),
        (58.085, d8, None),
        (INF, 10.0, None),
        (INF, d10, None),  # 10
        (12.581, 3.92, 1.58913),
        (-22.606, 0.2, None),
        (8.478, 4.61, 1.497),
        (-24.391, 0.7, 1.90366),
        (7.231, d15, None),  # 15
        (22.237, 2.0, 1.52542),
        (-33.25, d17, None),
        (INF, 0.85, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 0.6, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7630142B2/example-4")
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
