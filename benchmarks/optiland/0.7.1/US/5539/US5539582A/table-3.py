"""Zoom lens, 7 elements, 36 to 101.8 mm, f/4.1 to 8.2. Optiland 0.7.1.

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

POSITIONS = {  # d4, d5, d12, d16
    1: (17.193, 6.125, 11.996, 12.616766),
    2: (7.79, 6.125, 5.688, 34.325762),
    3: (2.101, 1.125, 2.5, 64.201412),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -8.0644e-06, 3.1161e-07, -1.0303e-08, 1.3163e-10, -1.1772e-12),
    7: (0.0, 2.9256e-05, 1.6918e-07, -4.8913e-09, -9.0163e-12, -1.9732e-14),
    13: (0.0, 4.2605e-05, -1.354e-07, 7.1363e-09, -3.5864e-11, 5.9236e-15),
}  # fmt: skip


def rows(d4, d5, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (298.861, 1.449, 1.72),  # 1
        (17.923, 1.59, None),
        (19.377, 5.5, 1.66446),
        (70.592, d4, None),
        (INF, d5, None),  # 5
        (14.401, 3.713, 1.62041),
        (-503.36, 1.209, None),
        (-59.475, 4.251, 1.84666),
        (16.422, 0.55, None),
        (25.229, 3.754, 1.68893),  # 10
        (-21.86, 1.0, None),
        (INF, d12, None),
        (-57.921, 3.5, 1.5834),
        (-18.939, 2.902, None),
        (-11.752, 1.56, 1.72),  # 15
        (-171.924, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5539582A/table-3")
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
