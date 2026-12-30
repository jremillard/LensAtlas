"""Zoom lens, 8 elements, 28.8 to 82.5 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d12, d16
    1: (0.5, 6.644, 7.0, 40.48297),
    2: (17.615, 3.974, 4.0, 49.6547),
    3: (33.381, 3.0, 1.0, 57.13191),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -2.0833e-05, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -8.3496e-06, -4.7661e-07, -1.0715e-09, 1.1685e-11, 1.3728e-13),
    9: (0.0, 1.6433e-06, 1.194e-08, 8.4074e-11, 3.9897e-13, 1.6964e-15),
    10: (0.0, 3.19e-05, 8.8766e-08, 6.1897e-10, 2.9539e-13, -4.3688e-14),
    11: (0.0, -2.8654e-05, -1.985e-07, -1.741e-09, -3.8472e-12, 3.7983e-14),
    13: (0.0, -3.341e-05, -1.9936e-07, -9.566e-10, -9.9511e-12, -7.1292e-14),
    14: (0.0, 3.177e-05, 6.7516e-08, -1.6717e-09, -3.3929e-11, -2.9236e-13),
    15: (0.0, -4.5926e-05, -1.991e-07, -5.039e-09, -1.4139e-11, 7.3896e-14),
}  # fmt: skip


def rows(d5, d11, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (74.709, 1.7, 1.84666),  # 1
        (51.0, 10.0, 1.67),
        (488.577, 0.1, None),
        (34.192, 4.0, 1.7725),
        (35.939, d5, None),  # 5
        (22.823, 2.5, 1.7725),
        (10.428, 7.0, None),
        (3773.584, 2.0, 1.7725),
        (16.344, 1.584, None),
        (25.086, 2.0, 1.80515),  # 10
        (109.599, d11, None),
        (INF, d12, None),
        (13.814, 8.0, 1.4931),
        (-19.221, 1.0, None),
        (37.466, 2.868, 1.84666),  # 15
        (19.439, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5257135A/embodiment-23")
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
