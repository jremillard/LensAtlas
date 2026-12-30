"""Zoom lens, 11 elements, 102 to 195 mm, f/5.7. Optiland 0.7.1.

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

POSITIONS = {  # d5, d9, d17, d21
    1: (2.5, 24.0, 29.734, 36.430033),
    2: (36.594, 9.5, 16.148, 50.013121),
    3: (60.512, 4.0, 3.1, 63.06017),
}


def rows(d5, d9, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (82.373, 2.0, 1.84666),  # 1
        (58.973, 3.5, 1.618),
        (488.563, 0.15, None),
        (55.294, 2.5, 1.618),
        (66.038, d5, None),  # 5
        (-73.867, 1.5, 1.62041),
        (55.236, 0.436, None),
        (54.613, 2.5, 1.80518),
        (124.396, d9, None),
        (82.422, 1.888, 1.61762),  # 10
        (-101.898, 0.15, None),
        (41.437, 2.162, 1.61762),
        (1153.747, 0.642, None),
        (-123.026, 4.036, 1.80518),
        (41.513, 5.056, None),  # 15
        (108.871, 2.198, 1.62588),
        (-58.09, d17, None),
        (-95.262, 3.0, 1.64769),
        (-29.916, 1.767, None),
        (-27.9, 1.8, 1.7425),  # 20
        (128.009, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4673258A/embodiment-8")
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
