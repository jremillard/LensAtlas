"""Zoom lens, 12 elements, 72 to 150 mm. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d20
    1: (1.6, 27.051, 0.3, 39.1927),
    2: (14.289, 13.162, 1.5, 39.06051),
    3: (19.843, 0.3, 8.809, 38.93529),
}


def rows(d5, d10, d13, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (62.296, 3.0, 1.7847),  # 1
        (41.37, 12.806, 1.4875),
        (-266.277, 0.3, None),
        (86.478, 4.095, 1.4875),
        (2731.894, d5, None),  # 5
        (-259.053, 2.0, 1.691),
        (65.984, 2.805, None),
        (-71.603, 2.0, 1.7433),
        (24.73, 4.755, 1.8467),
        (72.248, d10, None),  # 10
        (49.336, 2.0, 1.8467),
        (25.951, 6.287, 1.6667),
        (-133.121, d13, None),
        (22.123, 5.381, 1.4875),
        (-684.989, 2.0, 1.8042),  # 15
        (66.251, 29.67, None),
        (-14.503, 2.0, 1.531),
        (-31.216, 0.3, None),
        (120.523, 2.35, 1.8042),
        (-189.269, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4307943A/table-iii")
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
