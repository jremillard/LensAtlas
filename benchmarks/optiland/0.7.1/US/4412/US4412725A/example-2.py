"""Zoom lens, 8 elements, 20.6 to 38.6 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # d6, d16
    1: (31.21, 23.212218),
    2: (14.1, 27.330452),
    3: (1.02, 33.229454),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (40.7, 1.6, 1.83481),  # 1
        (23.588, 9.12, None),
        (-54.49, 1.36, 1.618),
        (485.0, 0.1, None),
        (60.078, 2.43, 1.80518),  # 5
        (126.23, d6, None),
        (75.21, 3.06, 1.804),
        (-123.305, 0.1, None),
        (19.175, 4.26, 1.72916),
        (50.501, 0.1, None),  # 10
        (22.534, 2.53, 1.618),
        (37.05, 2.08, None),
        (-115.546, 2.94, 1.80518),
        (15.718, 4.44, None),
        (89.373, 2.22, 1.83481),  # 15
        (-29.702, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4412725A/example-2")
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
