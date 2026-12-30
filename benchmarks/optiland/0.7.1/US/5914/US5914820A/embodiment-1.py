"""Zoom lens, 12 elements, 72.4 to 48.3 mm, f/2.97 to 2.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d16, d26
    1: (3.0, 27.918, 16.0, 7.823162),
    2: (19.734, 13.75, 23.0, 7.823006),
    3: (40.232, 2.5, 30.0, 7.822286),
}


def rows(d6, d12, d16, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (316.464, 2.5, 1.62041),  # 1
        (51.034, 8.5, None),
        (-1109.915, 2.5, 1.62041),
        (65.867, 2.0, None),
        (63.217, 6.5, 1.70055),  # 5
        (617.791, d6, None),
        (54.458, 5.0, 1.6228),
        (-1107.003, 3.0, None),
        (74.844, 3.0, 1.80518),
        (33.417, 2.0, None),  # 10
        (38.958, 5.0, 1.6228),
        (-412.104, d12, None),
        (57.598, 6.0, 1.7552),
        (79.864, 5.0, None),
        (-1091.012, 3.0, 1.65446),  # 15
        (52.634, d16, None),
        (-81.266, 2.5, 1.65446),
        (160.749, 4.0, None),
        (-517.221, 8.0, 1.62041),
        (-48.41, 0.1, None),  # 20
        (129.16, 7.0, 1.62041),
        (-276.582, 0.1, None),
        (53.499, 7.0, 1.62041),
        (128.208, 5.0, None),
        (INF, 40.0, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5914820A/embodiment-1")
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
