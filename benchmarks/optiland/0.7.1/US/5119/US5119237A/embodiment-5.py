"""Zoom lens, 9 elements, 10.3 to 26.19 mm, f/2.33 to 2.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.51  # no value depends on it

POSITIONS = {  # d4, d9, d10, d18, d23
    1: (1.0, 10.062, 4.213, 1.0, 1.27696),
    2: (5.595, 5.467, 2.741, 2.472, 1.277111),
    3: (10.062, 1.0, 1.8, 3.413, 1.27699),
}


def rows(d4, d9, d10, d18, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (25.5444, 1.5, 1.84666),  # 1
        (15.6418, 0.27, None),
        (17.3749, 4.0, 1.6968),
        (-69.0299, d4, None),
        (395.7212, 0.9, 1.72),  # 5
        (11.8571, 1.74, None),
        (-10.3805, 0.8, 1.6228),
        (17.2915, 1.85, 1.84666),
        (-62.4366, d9, None),
        (INF, d10, None),  # 10
        (15.84, 2.5, 1.6968),
        (-31.027, 0.2, None),
        (12.3184, 3.9771, 1.60311),
        (-40.7505, 0.36, None),
        (-15.8226, 5.5621, 1.80518),  # 15
        (8.5694, 0.66, None),
        (23.6229, 3.0, 1.834),
        (-14.6232, d18, None),
        (INF, 1.6, 1.51633),
        (INF, 4.4, 1.54771),  # 20
        (INF, 2.6, None),
        (INF, 0.6, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5119237A/embodiment-5")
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
