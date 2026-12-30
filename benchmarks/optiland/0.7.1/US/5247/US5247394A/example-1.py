"""Reproduction lens, 8 elements, 82.6 to 81.45 mm, f/5.21 to 5.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (12.236, 49.6698),
    2: (10.169, 48.40382),
    3: (8.11, 47.23039),
}


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (91.414, 5.0, 1.67003),  # 1
        (1072.816, 0.475, None),
        (25.215, 8.418, 1.72916),
        (42.346, 3.708, 1.72825),
        (19.441, 24.339, None),  # 5
        (-15.057, 2.0, 1.64769),
        (-41.046, 4.422, 1.744),
        (-19.603, 0.1, None),
        (1727.175, 4.0, 1.58313),
        (-65.135, d10, None),  # 10
        (-216.331, 2.5, 1.76182),
        (89.267, 2.784, None),
        (99.749, 7.0, 1.7495),
        (-99.749, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5247394A/example-1")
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
