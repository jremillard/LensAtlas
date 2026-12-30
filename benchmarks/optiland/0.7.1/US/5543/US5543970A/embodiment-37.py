"""Zoom lens, 9 elements, 7.7 to 58.4 mm, f/1.63 to 2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d10, d11, d19, d21
    1: (30.461, 1.4, 11.0, 6.0, 5.676138),
    2: (15.938, 15.923, 5.503, 11.47, 5.685032),
    3: (1.0, 30.861, 9.104, 7.896, 5.675526),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.0, 0.00027392, -6.6226e-07, 7.0141e-08),
}  # fmt: skip


def rows(d4, d10, d11, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (30.581, 1.3, 1.84666),  # 1
        (20.325, 1.5, None),
        (21.922, 5.7, 1.713),
        (-1067.213, d4, None),
        (42.31, 0.9, 1.805),  # 5
        (11.119, 3.0, None),
        (-30.601, 0.9, 1.7725),
        (13.279, 1.4, None),
        (16.761, 2.6, 1.76182),
        (-184.356, d10, None),  # 10
        (INF, d11, None),
        (13.173, 4.8, 1.60311),
        (103.283, 0.1, None),
        (14.126, 3.1, 1.67),
        (32.754, 0.7, None),  # 15
        (131.179, 1.3, 1.84666),
        (13.177, 1.4, None),
        (13.414, 2.4, 1.60311),
        (104.28, d19, None),
        (INF, 4.0, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-37")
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
