"""Zoom lens, 13 elements, 4.63 to 54.8 mm, f/1.85 to 2.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d10, d14, d16, d21, d23
    1: (0.6, 24.4, 1.0, 6.21, 6.12, 2.004067),
    2: (11.79, 12.71, 1.5, 3.4, 8.93, 1.997565),
    3: (19.36, 3.0, 3.64, 5.94, 6.4, 1.995909),
    4: (0.6, 24.4, 1.0, 6.19, 6.14, 2.00508),
    5: (19.36, 3.0, 3.64, 3.12, 9.21, 1.99234),
}


def rows(d5, d10, d14, d16, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (57.648, 0.8, 1.80518),  # 1
        (24.84, 6.5, 1.58913),
        (-231.324, 0.2, None),
        (22.105, 4.1, 1.6968),
        (67.519, d5, None),  # 5
        (101.528, 0.65, 1.7725),
        (6.841, 3.7, None),
        (-19.081, 0.6, 1.7725),
        (9.412, 2.2, 1.84666),
        (109.511, d10, None),  # 10
        (52.69, 1.85, 1.62299),
        (-24.624, 0.2, None),
        (11.143, 2.5, 1.48749),
        (-30.873, d14, None),
        (-17.716, 0.65, 1.6968),  # 15
        (16.634, d16, None),
        (32.119, 2.3, 1.6968),
        (-25.533, 0.2, None),
        (13.681, 0.6, 1.84666),
        (6.58, 3.3, 1.58913),  # 20
        (156.199, d21, None),
        (INF, 4.9, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5388004A/example-1")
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
