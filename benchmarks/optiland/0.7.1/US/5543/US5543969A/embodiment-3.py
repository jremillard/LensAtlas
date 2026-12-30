"""Zoom lens, 10 elements, 6.15 to 17.5 mm, f/2 to 2.8. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d20, d22
    1: (3.6, 19.58, 1.5, 0.011179),
    2: (10.34, 8.05, 6.29, 0.009775),
    3: (9.99, 3.0, 11.71, -0.01798),
}


def rows(d4, d10, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (53.595, 1.4, 1.80518),  # 1
        (36.114, 0.0, None),
        (36.114, 2.85, 1.6968),
        (-346.993, d4, None),
        (18.487, 1.0, 1.7725),  # 5
        (5.744, 3.46, None),
        (-14.666, 1.0, 1.7725),
        (31.999, 0.1, None),
        (14.503, 2.3, 1.84666),
        (-319.236, d10, None),  # 10
        (-309.023, 1.92, 1.6968),
        (-19.418, 0.1, None),
        (14.518, 3.1, 1.7725),
        (-106.483, 0.36, None),
        (-26.562, 1.0, 1.84666),  # 15
        (26.562, 2.16, None),
        (17.284, 3.5, 1.80518),
        (10.313, 0.46, None),
        (18.044, 2.4, 1.7725),
        (-18.044, d20, None),  # 20
        (INF, 17.0, 1.49782),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543969A/embodiment-3")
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
