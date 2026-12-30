"""Zoom lens, 15 elements, 152.91 to 294 mm, f/5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d29
    1: (4.55, 40.74, 90.714439),
    2: (12.77, 25.61, 97.636532),
    3: (20.76, 2.02, 113.240174),
}


def rows(d8, d15, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (132.567, 2.6, 1.72825),  # 1
        (101.001, 0.2, None),
        (102.442, 7.78, 1.497),
        (-455.02, 13.75, None),
        (93.21, 2.4, 1.62588),  # 5
        (59.489, 0.27, None),
        (59.954, 8.11, 1.497),
        (1219.994, d8, None),
        (662.798, 1.8, 1.6935),
        (68.719, 3.73, None),  # 10
        (-113.449, 1.8, 1.6779),
        (60.403, 4.86, 1.80518),
        (-318.105, 1.25, None),
        (-100.33, 1.8, 1.7725),
        (580.386, d15, None),  # 15
        (INF, 2.0, None),
        (742.799, 2.88, 1.6968),
        (-197.523, 0.1, None),
        (166.711, 5.42, 1.51633),
        (-74.997, 1.8, 1.80518),  # 20
        (-192.798, 0.62, None),
        (39.454, 5.2, 1.48749),
        (106.117, 6.19, None),
        (-537.502, 1.8, 1.80518),
        (239.534, 27.25, None),  # 25
        (136.649, 4.2, 1.60342),
        (-103.545, 17.76, None),
        (-32.608, 2.2, 1.6968),
        (-88.75, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6778329B2/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
