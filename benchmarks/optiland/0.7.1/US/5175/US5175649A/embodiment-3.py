"""Zoom lens, 7 elements, 10 to 20 mm, f/2.8 to 3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.5  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (18.481, 7.884, 1.166794),
    2: (8.493, 10.521, 1.165484),
    3: (1.0, 14.479, 1.158908),
}


def rows(d6, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (32.0139, 1.0, 1.7725),  # 1
        (10.2867, 3.0936, None),
        (-22.2287, 1.0, 1.7725),
        (-44.9979, 0.2528, None),
        (18.6731, 1.9, 1.80518),  # 5
        (37.4493, d6, None),
        (INF, 0.2, None),
        (31.182, 1.9, 1.757),
        (-28.8371, 0.2, None),
        (7.8033, 3.408, 1.57309),  # 10
        (-21.0177, 3.7286, 1.80518),
        (6.0963, 4.2461, None),
        (18.57, 1.9, 1.7725),
        (-32.8903, d14, None),
        (INF, 0.6, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175649A/embodiment-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
