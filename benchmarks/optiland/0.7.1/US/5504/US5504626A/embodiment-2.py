"""Zoom lens, 11 elements, 29 to 106.1 mm, f/4.6 to 5.84. Optiland 0.7.1.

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

POSITIONS = {  # d6, d8, d13, d17, d21
    1: (12.5, 36.8939, 2.8, 16.8866, 38.856987),
    2: (5.0, 13.3636, 6.7678, 9.6571, 58.078467),
    3: (1.3, 1.465, 12.2407, 1.8, 89.463342),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    19: (0.0, 1.867e-05, 9.9813e-09, 5.8878e-10, -3.5096e-12, 1.5481e-16),
}  # fmt: skip


def rows(d6, d8, d13, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (134.7423, 2.2, 1.7432),  # 1
        (27.0821, 7.0, None),
        (-435.7754, 1.9, 1.757),
        (48.3279, 0.15, None),
        (36.7495, 4.5, 1.84666),  # 5
        (131.8168, d6, None),
        (62.2161, 2.0, 1.48749),
        (44.1464, d8, None),
        (45.5286, 1.5, 1.84666),
        (21.5496, 6.5, 1.713),  # 10
        (-97.3091, 0.15, None),
        (25.2128, 4.85, 1.48749),
        (INF, d13, None),
        (INF, 1.0, None),
        (-95.6768, 3.5, 1.80518),  # 15
        (-17.3663, 1.4, 1.762),
        (39.8484, d17, None),
        (88.516, 4.0, 1.53996),
        (-39.4021, 0.15, None),
        (-97.5417, 1.6, 1.80518),  # 20
        (215.6004, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5504626A/embodiment-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
