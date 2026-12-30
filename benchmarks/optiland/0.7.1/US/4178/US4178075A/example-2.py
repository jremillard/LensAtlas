"""Objective for an image intensifier tube, with barrel distortion, 10 elements, 100 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (164.764, 11.5, 1.784272),  # 1
    (426.423, 0.5, None),
    (124.141, 22.44, 1.788309),
    (-238.359, 5.88, 1.698951),
    (215.33, 16.648, None),  # 5
    (-173.697, 6.255, 1.647689),
    (84.938, 11.559, None),
    (135.873, 13.183, 1.6968),
    (-413.673, 14.164, None),
    (104.714, 28.61, 1.6968),  # 10
    (-180.357, 5.004, 1.584064),
    (-582.824, 0.5, None),
    (195.284, 32.537, 1.6968),
    (-70.124, 5.004, 1.698951),
    (-391.939, 17.069, None),  # 15
    (-77.91, 4.003, 1.917613),
    (667.205, 3.729, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4178075A/example-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
