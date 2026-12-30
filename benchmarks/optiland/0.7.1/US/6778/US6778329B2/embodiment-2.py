"""Zoom lens, 15 elements, 152.9 to 294 mm, f/5.7. Optiland 0.7.1.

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
    1: (2.0, 34.88, 103.933251),
    2: (9.97, 22.58, 108.261452),
    3: (17.29, 2.03, 121.502405),
}


def rows(d8, d15, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (122.865, 2.6, 1.6668),  # 1
        (81.0, 0.2, None),
        (84.918, 9.11, 1.497),
        (-309.662, 9.12, None),
        (75.041, 2.4, 1.6727),  # 5
        (55.192, 0.31, None),
        (55.947, 8.47, 1.497),
        (3397.44, d8, None),
        (-2677.906, 1.8, 1.65844),
        (55.106, 4.51, None),  # 10
        (-106.761, 1.8, 1.60311),
        (48.831, 5.1, 1.80518),
        (-1018.765, 1.84, None),
        (-96.587, 1.8, 1.7725),
        (304.686, d15, None),  # 15
        (INF, 2.0, None),
        (2250.387, 2.89, 1.58913),
        (-147.496, 0.1, None),
        (179.118, 5.96, 1.51633),
        (-60.468, 1.8, 1.74077),  # 20
        (-211.101, 0.1, None),
        (39.091, 5.65, 1.48749),
        (151.744, 15.05, None),
        (-4743.008, 1.8, 1.80518),
        (300.763, 27.44, None),  # 25
        (130.315, 3.0, 1.80518),
        (-778.634, 8.13, None),
        (-31.387, 2.2, 1.834),
        (-50.632, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6778329B2/embodiment-2")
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
