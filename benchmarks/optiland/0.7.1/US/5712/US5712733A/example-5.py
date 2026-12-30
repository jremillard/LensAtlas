"""Zoom lens, 10 elements, 1 to 16 mm, f/1.65 to 2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d15, d21
    1: (0.22, 5.78, 2.46, 1.476668),
    2: (4.04, 1.96, 1.35, 2.585263),
    3: (5.12, 0.88, 2.68, 1.255535),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.8542, -0.004817, -0.0003602, 9.95e-07, 6.594e-06),
    19: (13.35, 0.01032, -0.001214, 2.264e-05, 0.000333),
}  # fmt: skip


def rows(d5, d11, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (10.951, 0.31, 1.84666),  # 1
        (5.725, 1.2, 1.603412),
        (-107.51, 0.05, None),
        (5.361, 0.73, 1.712995),
        (15.593, d5, None),  # 5
        (14.951, 0.14, 1.772499),
        (1.359, 0.61, None),
        (-2.942, 0.14, 1.696797),
        (2.942, 0.18, None),
        (2.971, 0.36, 1.84666),  # 10
        (33.715, d11, None),
        (INF, 0.26, None),
        (4.129, 1.07, 1.583126),
        (-3.446, 0.17, 1.834),
        (-6.892, d15, None),  # 15
        (3.068, 0.17, 1.84666),
        (1.775, 0.02, None),
        (1.816, 0.99, 1.583126),
        (-6.754, 0.71, None),
        (INF, 1.03, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5712733A/example-5")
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
