"""Zoom lens, 11 elements, 9.259 to 26.147 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.46  # no value depends on it

POSITIONS = {  # d6, d11, d13, d29
    1: (1.0, 0.64, 14.117, 0.04015),
    2: (8.306, 1.96, 5.491, 0.074642),
    3: (13.857, 0.6, 1.3, 0.064093),
}


def rows(d6, d11, d13, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (58.706, 1.6, 1.84666),  # 1
        (32.794, 0.08, None),
        (34.017, 3.6, 1.60311),
        (-296.631, 0.15, None),
        (27.395, 2.9, 1.6968),  # 5
        (126.296, d6, None),
        (94.281, 0.9, 1.834),
        (9.358, 2.5, None),
        (-13.184, 0.9, 1.7432),
        (13.184, 2.2, 1.84666),  # 10
        (-93.335, d11, None),
        (47.879, 1.6, 1.834),
        (-98.202, d13, None),
        (INF, 1.6, None),
        (13.864, 2.8, 1.70154),  # 15
        (-68.497, 0.46, None),
        (-13.78, 6.0, 1.80518),
        (20.917, 0.38, None),
        (54.935, 2.8, 1.6968),
        (-14.935, 0.15, None),  # 20
        (31.293, 2.5, 1.6968),
        (-31.293, 13.15, None),
        (INF, 1.0, 1.51633),
        (INF, 4.8, 1.54771),
        (INF, 1.0, None),  # 25
        (INF, 0.7, 1.51633),
        (INF, 0.31, None),
        (INF, 0.6, 1.48749),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5168402A/embodiment-2")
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
