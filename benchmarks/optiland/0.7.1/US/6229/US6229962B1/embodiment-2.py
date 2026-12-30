"""Zoom lens, 11 elements, 5.2 to 29 mm, f/2.8 to 3.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d11, d15, d20
    1: (1.0, 26.3, 8.89, 18.734386),
    2: (16.29, 13.03, 5.99, 22.841212),
    3: (35.03, 3.27, 4.76, 26.155473),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 2.67251e-05, 7.33842e-09, -4.3752e-09, 1.82523e-11),
    17: (0.0, 3.4472e-05, 5.04543e-08, -7.56036e-10, 1.55454e-12),
}  # fmt: skip


def rows(d5, d11, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (249.726, 3.02, 1.80518),  # 1
        (46.958, 7.92, 1.60311),
        (-219.555, 0.1, None),
        (42.049, 4.22, 1.834),
        (113.373, d5, None),  # 5
        (34.905, 1.01, 1.7725),
        (9.0, 6.0, None),
        (-18.322, 1.01, 1.816),
        (16.0, 0.3, None),
        (16.833, 3.66, 1.84666),  # 10
        (-44.925, d11, None),
        (INF, 3.73, None),
        (-13.028, 1.0, 1.84666),
        (-20.86, 1.15, 1.62012),
        (-20.453, d15, None),  # 15
        (31.685, 6.0, 1.67003),
        (-28.987, 8.26, None),
        (34.822, 1.5, 1.84666),
        (13.128, 8.95, 1.60311),
        (-28.467, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6229962B1/embodiment-2")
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
