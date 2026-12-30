"""Zoom lens, 7 elements, 39.1 to 67.9 mm, f/3.6 to 6.3. Optiland 0.7.1.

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

POSITIONS = {  # d7, d11, d13
    1: (11.42, 1.662, 9.740968),
    2: (5.603, 17.742, 9.750906),
    3: (1.187, 38.922, 9.766742),
}


def rows(d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (12.462, 2.4, 1.8503),  # 1
        (42.819, 0.46, None),
        (-93.455, 0.8, 1.68893),
        (11.13, 5.27, None),
        (25.614, 0.75, 1.80518),  # 5
        (17.586, 2.8, 1.58913),
        (-21.238, d7, None),
        (-35.618, 3.6, 1.53172),
        (-14.709, 2.38, None),
        (-12.765, 1.3, 1.62041),  # 10
        (185.129, d11, None),
        (-730.371, 5.1, 1.72),
        (-53.028, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4854683A/example-3")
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
