"""Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.23 to 1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d17
    1: (29.756, 1.4, 5.9, 5.0, 10.384853),
    2: (14.305, 16.851, 3.077, 7.823, 10.385833),
    3: (2.001, 29.155, 5.84, 5.06, 10.38593),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 0.00012378, 9.24e-08, 1.4925e-08),
    10: (0.0, -1.8404e-05, -3.5127e-08, -4.027e-10),
    14: (0.0, -8.6399e-05, 1.6283e-07, 8.9459e-10),
}  # fmt: skip


def rows(d4, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (33.284, 1.5, 1.84666),  # 1
        (21.463, 1.4, None),
        (23.115, 5.2, 1.713),
        (-370.582, d4, None),
        (-32.771, 1.2, 1.7725),  # 5
        (9.565, 3.7, None),
        (-233.894, 1.9, 1.84666),
        (-32.174, d8, None),
        (INF, d9, None),
        (17.038, 4.9, 1.7725),  # 10
        (-73.606, 5.3, None),
        (-24.98, 2.1, 1.84666),
        (20.337, 1.9, None),
        (24.163, 4.6, 1.713),
        (-16.53, d15, None),  # 15
        (INF, 5.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-4")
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
