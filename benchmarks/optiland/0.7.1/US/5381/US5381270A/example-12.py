"""Zoom lens, 8 elements, 36 to 68 mm, f/3.95 to 7.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (8.88, 9.909181),
    2: (5.7, 21.31543),
    3: (3.53, 36.025117),
}


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (23.152, 2.19, 1.51742),  # 1
        (152.379, 1.18, None),
        (-16.512, 0.8, 1.8042),
        (-89.189, 4.34, None),
        (-875.652, 2.84, 1.54072),  # 5
        (-9.941, 0.25, None),
        (-9.493, 0.8, 1.84666),
        (-13.77, 0.2, None),
        (29.827, 2.84, 1.48749),
        (-32.265, d10, None),  # 10
        (-308.1, 3.16, 1.5927),
        (-15.487, 1.26, None),
        (-15.922, 1.2, 1.7725),
        (429.026, 3.56, None),
        (-11.486, 1.3, 1.7725),  # 15
        (-33.383, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5381270A/example-12")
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
