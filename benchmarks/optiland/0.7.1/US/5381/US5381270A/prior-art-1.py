"""Zoom lens, 8 elements, 41.35 to 68.45 mm, f/3.8 to 4.8. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (19.185, 8.601632),
    2: (13.255, 18.989397),
    3: (5.0, 42.931876),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (20.697, 2.5, 1.65844),  # 1
        (59.828, 2.0, None),
        (-28.495, 2.5, 1.834),
        (28.332, 0.7, None),
        (48.125, 4.55, 1.80518),  # 5
        (21.419, 7.1, 1.8061),
        (-25.109, 0.2, None),
        (41.523, 2.0, 1.58913),
        (225.907, d9, None),
        (-123.128, 2.4, 1.79952),  # 10
        (-25.427, 0.1, None),
        (-49.227, 1.5, 1.7859),
        (141.008, 5.0, None),
        (-15.852, 1.2, 1.7725),
        (-37.004, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5381270A/prior-art-1")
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
