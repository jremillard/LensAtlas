"""Zoom lens, 10 elements, 6.161 to 60.2 mm, f/1.67 to 2.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d10, d12, d18, d21
    1: (1.0, 20.353, 8.497, 2.019, 1.9381),
    2: (15.02, 6.333, 3.353, 7.163, 1.9384),
    3: (18.762, 2.591, 6.782, 3.734, 1.9401),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (-0.274177, -1.31128e-06, -7.58237e-07, -8.43873e-09, 3.01261e-10, -1.17026e-13, -1.30468e-13),
    12: (17.8535, 6.07434e-05, -5.50251e-07, 7.86301e-09, -4.02727e-10, 6.03112e-12, -7.14396e-14),
    15: (35.3841, 5.16095e-05, 1.40187e-06, 1.61737e-09, 1.78314e-10, -1.98764e-11, 1.07424e-13),
    16: (-3.74641, 0.000128704, 3.2444e-06, 2.36725e-08, -4.29119e-10, 1.98064e-13, -1.25096e-13),
}  # fmt: skip


def rows(d5, d10, d12, d18, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (40.48, 1.0, 1.80518),  # 1
        (22.263, 6.5, 1.58913),
        (-86.385, 0.15, None),
        (19.537, 2.5, 1.60311),
        (34.061, d5, None),  # 5
        (34.061, 0.7, 1.7725),
        (7.704, 2.81, None),
        (-9.296, 0.7, 1.7725),
        (8.159, 2.5, 1.84666),
        (-202.944, d10, None),  # 10
        (20.149, 2.8, 1.51565),
        (-40.032, d12, None),
        (-12.289, 0.7, 1.84666),
        (-52.539, 0.15, None),
        (69.448, 2.4, 1.51565),  # 15
        (-15.345, 0.15, None),
        (72.398, 4.4, 1.51633),
        (-11.254, d18, None),
        (INF, 20.0, 1.58913),
        (INF, 3.8, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5235466A/embodiment-2")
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
