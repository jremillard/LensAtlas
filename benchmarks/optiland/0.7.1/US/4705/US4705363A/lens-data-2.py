"""Zoom lens, 16 elements, 36 to 131 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d14, d25, d26, d31
    1: (1.251, 25.8496, 4.1221, 1.3912, 4.2, 45.476028),
    2: (15.693, 11.4076, 4.4405, 0.7147, 19.0, 45.442886),
    3: (22.416, 4.6846, 3.62, 8.2583, 19.0, 45.419865),
    4: (26.151, 0.9496, 1.8277, 13.7856, 19.0, 45.400038),
}


def rows(d5, d13, d14, d25, d26, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (140.85, 2.5, 1.80518),  # 1
        (54.67, 9.3, 1.65844),
        (-2123.39, 0.12, None),
        (56.28, 5.97, 1.6968),
        (270.49, d5, None),  # 5
        (214.21, 1.5, 1.883),
        (21.3, 5.58, None),
        (-59.61, 1.2, 1.883),
        (73.22, 2.32, None),
        (44.56, 4.54, 1.84666),  # 10
        (-41.57, 1.81, None),
        (-32.13, 1.05, 1.834),
        (-177.59, d13, None),
        (INF, d14, None),
        (130.36, 2.45, 1.65844),  # 15
        (-224.31, 0.12, None),
        (60.43, 2.45, 1.65844),
        (145.24, 0.12, None),
        (39.25, 2.26, 1.72342),
        (89.12, 0.12, None),  # 20
        (25.86, 7.44, 1.51742),
        (-247.59, 5.9, 1.84666),
        (19.58, 4.92, None),
        (143.91, 3.32, 1.67003),
        (-48.33, d25, None),  # 25
        (INF, d26, None),
        (-52.38, 1.4, 1.7725),
        (486.72, 2.48, 1.51742),
        (-332.31, 2.45, None),
        (128.7, 4.83, 1.62299),  # 30
        (-53.21, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4705363A/lens-data-2")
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
print(json.dumps(out))
