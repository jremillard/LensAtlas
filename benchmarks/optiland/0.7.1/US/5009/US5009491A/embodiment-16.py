"""Zoom lens, 11 elements, 9.75 to 28 mm, f/1.03 to 1.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (31.861, 1.5, 0.02660631),
    2: (15.773, 8.641, 0.02666502),
    3: (1.9, 26.325, 0.02679708),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (498.738, 1.2, 1.691),  # 1
        (46.086, 1.9, None),
        (-86.045, 1.2, 1.691),
        (23.843, 3.4, 1.7552),
        (79.93, d5, None),  # 5
        (144.02, 2.8, 1.713),
        (-54.318, 0.1, None),
        (36.851, 4.9, 1.713),
        (-24.082, 1.1, 1.80518),
        (-102.904, d10, None),  # 10
        (INF, 1.5, None),
        (11.333, 5.0, 1.7725),
        (12.134, 2.5, None),
        (-37.157, 1.5, 1.7569),
        (9.871, 2.6, None),  # 15
        (-258.654, 2.0, 1.713),
        (-16.929, 0.1, None),
        (16.67, 2.9, 1.713),
        (-22.962, 2.0, None),
        (INF, 8.5, 1.45851),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-16")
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
