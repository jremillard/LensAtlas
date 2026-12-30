"""Zoom lens, 12 elements, 9.27 to 52.38 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d9, d12, d26
    1: (0.6, 0.8, 35.582, 0.251703),
    2: (20.994, 6.621, 9.367, 0.251616),
    3: (34.882, 0.8, 1.3, 0.25165),
}


def rows(d5, d9, d12, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (133.204, 1.5, 1.80518),  # 1
        (59.2562, 6.5, 1.60311),
        (-218.4745, 0.15, None),
        (46.7875, 4.3, 1.6968),
        (136.2198, d5, None),  # 5
        (74.8595, 0.9, 1.834),
        (16.5062, 4.3, None),
        (-22.9074, 0.9, 1.6968),
        (161.726, d9, None),
        (53.4934, 3.0, 1.84666),  # 10
        (-39.3515, 1.0, 1.6968),
        (368.8143, d12, None),
        (INF, 2.0, None),
        (19.8034, 4.5, 1.7725),
        (-59.8241, 0.75, None),  # 15
        (-27.0622, 1.0, 1.84666),
        (4023.1309, 9.5718, None),
        (70.2215, 4.5, 1.6968),
        (-27.051, 0.15, None),
        (20.5147, 3.0, 1.6968),  # 20
        (204.7427, 1.6, None),
        (-22.745, 1.0, 1.84666),
        (-134.7313, 4.0, None),
        (INF, 8.0, 1.51633),
        (INF, 5.1, 1.54771),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4969721A/embodiment-6")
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
