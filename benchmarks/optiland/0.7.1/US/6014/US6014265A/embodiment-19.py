"""Zoom lens, 7 elements, 32.33 to 121.25 mm, f/4.6 to 10.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d7, d11, d14
    1: (1.206, 2.03, 3.029, 13.201, 6.177),
    2: (9.792, 3.506, 5.933, 6.475, 26.818),
    3: (18.51, 6.878, 7.283, 1.723, 63.812),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (-0.0572, 8.7137e-05, -9.271e-08, 9.3414e-09, -1.6728e-11, -7.8891e-13),
    12: (-0.1666, 4.9107e-05, 4.4851e-08, 4.3985e-11, 4.4643e-12, -3.4192e-14),
}  # fmt: skip


def rows(d4, d6, d7, d11, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-39.6039, 1.8754, 1.84666),  # 1
        (-276.2516, 1.5832, None),
        (109.0209, 3.1462, 1.48749),
        (-36.6668, d4, None),
        (14.6902, 2.1417, 1.7552),  # 5
        (23.73, d6, None),
        (INF, d7, None),
        (-13.9665, 1.8384, 1.80518),
        (-23.0892, 1.7116, None),
        (45.6985, 4.1799, 1.51633),  # 10
        (-14.7122, d11, None),
        (-13.8395, 2.4679, 1.72),
        (-14.7333, 1.7331, 1.816),
        (-221.8476, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6014265A/embodiment-19")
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
