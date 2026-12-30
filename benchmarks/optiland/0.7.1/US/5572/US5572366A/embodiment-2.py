"""Reproduction lens, 8 elements, 263.86 to 233.36 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d15, d17
    1: (2.0, 3.78, 495.8415),
    2: (12.9, 19.04, 653.6862),
    3: (19.09, 12.84, 315.8829),
}


def rows(d2, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-107.346, 2.8, 1.51825),  # 1
        (-272.652, d2, None),
        (81.197, 10.16, 1.66152),
        (-161.842, 8.28, None),
        (-129.898, 2.52, 1.63004),  # 5
        (64.386, 3.66, None),
        (112.975, 3.28, 1.72794),
        (INF, 1.0, None),
        (INF, 1.0, None),
        (INF, 3.28, 1.72794),  # 10
        (-112.975, 3.66, None),
        (-64.386, 2.52, 1.63004),
        (129.898, 8.28, None),
        (161.842, 10.16, 1.66152),
        (-81.197, d15, None),  # 15
        (272.652, 2.8, 1.51825),
        (107.346, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5572366A/embodiment-2")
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
