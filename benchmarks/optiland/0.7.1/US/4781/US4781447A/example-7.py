"""Zoom lens, 7 elements, 39.1 to 73.7 mm, f/3.6 to 6.8. Optiland 0.7.1.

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

POSITIONS = {  # d7, d11, d13
    1: (11.534, 1.875, 7.221718),
    2: (5.795, 19.182, 7.222364),
    3: (1.614, 42.934, 7.220717),
}


def rows(d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (13.639, 2.07, 1.8061),  # 1
        (42.302, 0.74, None),
        (-46.651, 0.8, 1.6),
        (12.988, 4.98, None),
        (37.225, 0.75, 1.84666),  # 5
        (16.578, 2.88, 1.7725),
        (-25.732, d7, None),
        (-52.485, 3.38, 1.5927),
        (-16.856, 2.346, None),
        (-14.37, 1.33, 1.7725),  # 10
        (162.724, d11, None),
        (213.51, 8.1, 1.491),
        (-46.158, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4781447A/example-7")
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
