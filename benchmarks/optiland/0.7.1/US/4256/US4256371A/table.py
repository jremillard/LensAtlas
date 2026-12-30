"""Zoom lens, 18 elements, 7.238 to 68.79 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17  # not given in the patent
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d11, d16, d33
    1: (1.0, 68.654, 2.006, 14.67086),
    2: (14.826, 47.639, 9.195, 14.67093),
    3: (28.652, 12.561, 30.446, 14.67097),
}


def rows(d6, d11, d16, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (191.7, 1.7, 1.80518),  # 1
        (58.385, 0.366, None),
        (62.232, 8.5, 1.64),
        (-168.79, 0.2, None),
        (43.4021, 6.5, 1.64),  # 5
        (207.42, d6, None),
        (267.23, 1.0, 1.713),
        (18.235, 5.3, None),
        (-29.654, 0.7, 1.6968),
        (18.9525, 4.5, 1.80518),  # 10
        (125.36, d11, None),
        (5852.3, 1.19, 1.80518),
        (43.22, 6.98, 1.64),
        (-37.9, 0.2, None),
        (38.2234, 3.7, 1.6516),  # 15
        (224.952, d16, None),
        (-60.061, 0.7, 1.6516),
        (21.63, 2.3, 1.80518),
        (50.002, 2.35, None),
        (INF, 11.0, 1.63854),  # 20
        (INF, 6.06, None),
        (21.63, 3.37, 1.762),
        (63.98, 2.62, None),
        (12.0776, 3.07, 1.713),
        (29.918, 1.83, 1.80518),  # 25
        (8.5258, 6.07, None),
        (-13.987, 1.0, 1.80518),
        (57.565, 3.96, 1.6779),
        (-19.74, 0.41, None),
        (117.089, 2.03, 1.66446),  # 30
        (-32.11, 0.1, None),
        (21.7328, 2.13, 1.58144),
        (-132.36, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4256371A/table")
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
