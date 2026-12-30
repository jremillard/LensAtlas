"""Zoom lens, 15 elements, 100 to 300 mm, f/5.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d14, d25
    1: (2.1914, 34.8926, 9.6343, 82.535219),
    2: (44.1, 17.3189, 6.2537, 82.542733),
    3: (57.9814, 0.05, 16.7544, 82.090521),
}


def rows(d6, d11, d14, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (103.274, 2.95, 1.80518),  # 1
        (73.48, 0.1, None),
        (73.48, 7.27, 1.43387),
        (-985.588, 0.2, None),
        (122.662, 4.91, 1.51633),  # 5
        (-3316.274, d6, None),
        (-324.819, 1.47, 1.6968),
        (52.115, 5.22, None),
        (-52.29, 1.47, 1.6968),
        (56.11, 3.54, 1.84666),  # 10
        (-1062.402, d11, None),
        (99.604, 6.88, 1.497),
        (-30.221, 2.36, 1.834),
        (-51.344, d14, None),
        (24.228, 8.36, 1.60311),  # 15
        (-238.298, 1.47, 1.7725),
        (73.152, 1.18, None),
        (42.215, 2.06, 1.834),
        (15.544, 6.68, 1.60729),
        (55.473, 5.75, None),  # 20
        (425.219, 3.44, 1.57501),
        (-48.214, 5.48, None),
        (-21.253, 0.98, 1.816),
        (29.054, 4.91, 1.62004),
        (-40.38, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4659189A/example-3")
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
