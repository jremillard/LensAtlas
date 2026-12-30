"""Zoom lens, 7 elements, 8.9 to 26.7 mm, f/2.8 to 4.246. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.45  # no value depends on it

POSITIONS = {  # d2, d7, d8, d12, d14, d19
    1: (1.022, 18.573, 13.776, 4.445, 11.868, 1.999875),
    2: (10.519, 9.076, 6.666, 7.421, 16.001, 2.000266),
    3: (17.595, 2.0, 2.0, 5.748, 22.341, 1.999663),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.4607e-06, 8.7595e-10, 1.4591e-11, -4.0171e-14),
    4: (0.0, -5.9752e-05, -1.1184e-07, -2.6701e-09, -6.9575e-12),
    9: (0.0, -0.00011563, -5.8566e-07, -3.0848e-09, -4.8687e-11),
    13: (0.0, -5.1534e-05, 1.9734e-07, -7.5561e-09, 7.3471e-11),
}  # fmt: skip


def rows(d2, d7, d8, d12, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (110.2121, 6.0, 1.49216),  # 1
        (-64.6133, d2, None),
        (-126.0608, 1.6, 1.49216),
        (14.0489, 11.0637, None),
        (-12.0152, 1.5, 1.48749),  # 5
        (-168.0278, 2.0, 1.84666),
        (-37.6785, d7, None),
        (INF, d8, None),
        (10.2335, 7.4642, 1.49216),
        (-31.1103, 0.15, None),  # 10
        (31.1135, 1.0, 1.84666),
        (10.3337, d12, None),
        (15.4408, 4.5, 1.49216),
        (-32.4998, d14, None),
        (INF, 1.6, 1.5242),  # 15
        (INF, 2.63, 1.54425),
        (INF, 1.0, None),
        (INF, 1.0, 1.5),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6016228A/example-3")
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
