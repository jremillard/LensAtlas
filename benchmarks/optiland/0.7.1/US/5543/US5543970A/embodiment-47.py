"""Zoom lens, 8 elements, 37.9 to 6.7 mm, f/2.38 to 2.06. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d9, d14, d16, d18
    1: (17.151, 1.0, 2.5, 0.4, 5.5, 0.135839),
    2: (9.502, 8.649, 2.125, 2.775, 3.5, 0.132805),
    3: (1.5, 16.651, 3.204, 3.696, 1.5, 0.131864),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -0.00013572, -5.7167e-06, 1.6836e-07, 9.6707e-11, -1.7261e-10),
    11: (0.0, 0.00044923, 4.1445e-06, 2.9866e-08, 5.1784e-09, 3.7212e-11),
    14: (0.0, 0.0001854, -3.077e-07, -1.0566e-07, -8.8115e-10, 1.1996e-11),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (18.249, 0.8, 1.84666),  # 1
        (12.465, 0.8, None),
        (13.272, 4.5, 1.72),
        (390.562, d4, None),
        (-68.833, 0.9, 1.7725),  # 5
        (6.688, 3.0, None),
        (-251.74, 2.5, 1.8335),
        (-26.466, d8, None),
        (INF, d9, None),
        (19.106, 1.5, 1.6968),  # 10
        (-43.02, 1.3, None),
        (43.787, 0.9, 1.84666),
        (10.192, 4.0, 1.6968),
        (-8.452, d14, None),
        (100.0, 0.9, 1.7725),  # 15
        (8.771, d16, None),
        (INF, 5.5, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-47")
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
