"""Zoom lens, 14 elements, 28.84 to 101.49 mm, f/3.8 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d20, d26
    1: (7.17, 2.6, 11.94, 6.959875),
    2: (2.94, 12.69, 5.96, 22.53507),
    3: (0.49, 23.55, 0.8, 48.98568),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (-0.2834, 1.509e-05, -2.356e-08, -1.656e-09),
}  # fmt: skip


def rows(d6, d11, d20, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (-89.96, 1.3, 1.7725),  # 1
        (31.72, 1.19, None),
        (56.05, 1.2, 1.713),
        (28.28, 0.88, None),
        (27.97, 2.6, 1.80518),  # 5
        (115.76, d6, None),
        (32.45, 0.9, 1.84666),
        (17.7, 2.5, 1.48749),
        (97.69, 0.3, None),
        (30.58, 2.8, 1.618),  # 10
        (-50.59, d11, None),
        (-17.19, 0.87, 1.64769),
        (-65.18, 1.1, None),
        (INF, 0.7, None),
        (-135.55, 0.8, 1.48749),  # 15
        (29.17, 2.68, 1.84666),
        (-46.54, 3.52, None),
        (43.19, 1.1, 1.84666),
        (12.16, 5.6, 1.58313),
        (-22.08, d20, None),  # 20
        (-44.97, 3.6, 1.84666),
        (-19.71, 0.15, None),
        (-22.98, 1.3, 1.804),
        (-243.3, 3.51, None),
        (-21.35, 1.5, 1.788),  # 25
        (-707.09, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5523888A/example-7")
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
