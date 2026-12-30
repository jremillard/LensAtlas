"""Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d11, d18, d24, d28
    1: (1.0, 30.658, 14.494, 3.0, 0.8207316),
    2: (18.453, 13.206, 9.838, 7.656, 0.8205116),
    3: (30.158, 1.5, 12.332, 5.162, 0.821051),
}


def rows(d6, d11, d18, d24, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (160.1139, 1.5, 1.80518),  # 1
        (56.7068, 0.6, None),
        (63.5411, 8.7, 1.60311),
        (-118.9448, 0.15, None),
        (34.664, 5.9, 1.60311),  # 5
        (96.5476, d6, None),
        (56.5891, 1.0, 1.834),
        (14.128, 5.8, None),
        (-16.8744, 1.0, 1.697),
        (21.7195, 3.8, 1.84666),  # 10
        (-80.2671, d11, None),
        (45.6568, 4.9, 1.7725),
        (-60.9922, 1.0, None),
        (INF, 3.0, None),
        (27.0781, 3.6, 1.6968),  # 15
        (158.3382, 1.8, None),
        (-55.6584, 1.1, 1.84666),
        (67.479, d18, None),
        (441.5308, 1.2, 1.84666),
        (29.7156, 1.0, None),  # 20
        (62.2357, 3.8, 1.6968),
        (-31.9184, 0.15, None),
        (21.5326, 3.3, 1.6968),
        (118.4843, d24, None),
        (INF, 14.0, 1.51633),  # 25
        (INF, 1.0, None),
        (INF, 6.0, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4818083A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
