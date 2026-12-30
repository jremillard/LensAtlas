"""Zoom lens, 10 elements, 83.2 to 192.94 mm. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d10, d13, d17
    1: (1.99, 25.94, 0.57, 20.1, 40.157643),
    2: (26.99, 16.9, 9.6, 11.07, 49.213996),
    3: (40.32, 6.84, 19.67, 1.0, 59.390691),
}


def rows(d4, d7, d10, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (53.19, 1.8, 1.80518),  # 1
        (38.99, 0.43, None),
        (43.24, 5.3, 1.60311),
        (-336.73, d4, None),
        (-47.51, 1.1, 1.8061),  # 5
        (28.75, 3.0, 1.80518),
        (1309.64, d7, None),
        (-116.99, 1.1, 1.84666),
        (91.0, 4.5, 1.60311),
        (-29.97, d10, None),  # 10
        (31.19, 5.8, 1.53172),
        (-32.04, 1.0, 1.834),
        (-105.71, d13, None),
        (-121.38, 2.8, 1.80518),
        (-28.71, 1.1, None),  # 15
        (-26.73, 1.2, 1.7725),
        (40.08, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5042927A/example-7")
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
