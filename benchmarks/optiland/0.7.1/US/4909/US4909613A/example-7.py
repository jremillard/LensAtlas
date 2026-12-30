"""Zoom lens, 11 elements, 38 to 114 mm, f/3.55 to 10.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d20
    1: (11.004, 2.412145),
    2: (4.212, 25.500583),
    3: (0.29, 65.541464),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 4.11843e-06, 2.99534e-08, -4.31082e-10),
    13: (0.0, 3.04853e-06, 1.30204e-07, -1.66599e-09),
}  # fmt: skip


def rows(d13, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (33.015, 3.52, 1.80518),  # 1
        (87.346, 2.1, None),
        (-23.343, 1.24, 1.7725),
        (-496.963, 3.838, None),
        (25.041, 2.4, 1.58913),  # 5
        (-37.941, 0.3, None),
        (-28.361, 0.9, 1.834),
        (30.569, 0.3, None),
        (49.729, 2.4, 1.58913),
        (-22.931, 0.2, None),  # 10
        (46.974, 0.9, 1.8061),
        (19.133, 2.4, 1.6968),
        (-37.12, d13, None),
        (-121.322, 3.4, 1.5927),
        (-24.488, 2.4, None),  # 15
        (-29.39, 1.1, 1.7725),
        (84.305, 6.0, None),
        (-15.366, 1.5, 1.8042),
        (162.163, 4.8, 1.84666),
        (-43.675, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4909613A/example-7")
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
