"""Zoom projection lens, 10 elements, 28.9 to 86.9 mm, f/3.85 to 5.88. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d15, d19
    1: (34.63, 2.02, 14.07, 39.315951),
    2: (12.75, 7.12, 8.97, 12.98),
    3: (1.1, 12.75, 3.34, 36.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 1.85409e-05, 1.98751e-08, 4.89571e-10, -3.02884e-12),
}  # fmt: skip


def rows(d6, d11, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (40.02, 1.8, 1.622992),  # 1
        (18.658, 9.38, None),
        (-87.765, 1.6, 1.603112),
        (40.889, 0.15, None),
        (28.885, 2.7, 1.84666),  # 5
        (52.234, d6, None),
        (53.877, 1.95, 1.670029),
        (-202.578, 0.15, None),
        (26.488, 1.0, 1.84666),
        (15.343, 5.16, 1.603112),  # 10
        (-108.654, d11, None),
        (INF, 1.62, None),
        (-65.732, 0.8, 1.647689),
        (13.285, 2.77, 1.761821),
        (42.673, d15, None),  # 15
        (-126.063, 1.0, 1.58306),
        (-390.038, 0.34, None),
        (-175.779, 2.32, 1.51633),
        (-30.398, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710931B1/example-1")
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
