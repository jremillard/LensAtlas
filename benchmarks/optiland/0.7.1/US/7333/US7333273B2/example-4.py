"""Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d12, d16, d21
    1: (32.3039, 1.9177, 9.463, 38.49944),
    2: (8.9287, 6.5244, 4.8668, 51.32407),
    3: (1.1, 9.7501, 1.6219, 66.49945),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 8.2214e-06, 3.3536e-09, -2.5614e-11, 4.9192e-14),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (95.7286, 1.0, 1.51742),  # 1
        (19.5918, 0.15, 1.55389),
        (17.4913, 7.4525, None),
        (-132.5935, 1.0, 1.51823),
        (29.4829, 5.7549, None),  # 5
        (41.3914, 2.5, 1.76182),
        (106.6932, d7, None),
        (75.4871, 2.5, 1.51742),
        (-40.2097, 0.1, None),
        (19.4944, 3.5, 1.51823),  # 10
        (-35.2115, 1.0, 1.74077),
        (110.7457, d12, None),
        (INF, 2.4103, None),
        (-44.074, 3.0, 1.80518),
        (-14.3817, 1.0, 1.7725),  # 15
        (42.8437, d16, None),
        (-142.553, 2.7062, 1.51742),
        (-18.5433, 0.1, None),
        (58.6387, 4.5744, 1.51823),
        (-15.5034, 1.0, 1.80518),  # 20
        (-51.5403, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7333273B2/example-4")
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
