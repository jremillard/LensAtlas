"""Zoom lens, 15 elements, 28.6 to 131 mm, f/4 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d17, d28
    1: (0.5, 21.68, 14.77, 37.140545),
    2: (5.82, 18.11, 13.01, 41.581626),
    3: (14.43, 12.77, 9.75, 49.714906),
    4: (29.95, 4.03, 2.96, 65.234075),
    5: (34.12, 1.55, 1.28, 68.168038),
}


def rows(d6, d13, d17, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (324.78, 1.5, 1.86074),  # 1
        (88.38, 2.0, None),
        (151.51, 8.0, 1.713),
        (-134.26, 0.1, None),
        (41.29, 4.8, 1.62041),  # 5
        (94.53, d6, None),
        (65.11, 1.0, 1.80411),
        (20.78, 6.0, None),
        (-34.06, 1.0, 1.80411),
        (50.02, 1.0, None),  # 10
        (42.35, 5.0, 1.80518),
        (-25.19, 1.0, 1.79668),
        (126.74, d13, None),
        (33.3, 5.0, 1.62041),
        (-31.52, 1.0, None),  # 15
        (-24.58, 1.2, 1.80518),
        (-52.53, d17, None),
        (60.35, 3.8, 1.62041),
        (-152.22, 0.1, None),
        (32.11, 3.5, 1.62041),  # 20
        (108.18, 3.5, None),
        (-100.29, 1.0, 1.7443),
        (26.85, 4.2, None),
        (-152.35, 3.4, 1.62041),
        (-34.45, 0.1, None),  # 25
        (60.65, 8.0, 1.60311),
        (-21.58, 1.0, 1.79631),
        (-209.93, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4657351A/embodiment-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
