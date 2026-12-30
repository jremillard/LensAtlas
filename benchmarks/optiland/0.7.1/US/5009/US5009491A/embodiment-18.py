"""Zoom lens, 11 elements, 9.75 to 28 mm, f/1.01 to 1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (28.416, 1.5, 0.2200911),
    2: (13.801, 9.56, 0.2200132),
    3: (1.2, 29.517, 0.2197351),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (84.791, 1.2, 1.7725),  # 1
        (39.747, 2.0, None),
        (-59.939, 1.2, 1.7725),
        (23.769, 2.8, 1.84666),
        (89.451, d5, None),  # 5
        (108.655, 1.1, 1.84666),
        (21.405, 4.7, 1.7725),
        (-59.355, 0.1, None),
        (39.65, 2.7, 1.7725),
        (-192.614, d10, None),  # 10
        (INF, 1.5, None),
        (11.617, 5.0, 1.7725),
        (14.318, 2.8, None),
        (-57.357, 1.6, 1.7569),
        (9.926, 2.3, None),  # 15
        (-346.548, 1.9, 1.7725),
        (-19.027, 0.1, None),
        (19.029, 2.6, 1.7725),
        (-31.627, 1.5, None),
        (INF, 8.5, 1.45851),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-18")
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
