"""Zoom lens, 7 elements, 10 to 25 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d2, d6, d8, d22
    1: (0.6, 0.8, 16.324, 0.265176),
    2: (8.658, 1.658, 7.408, 0.265388),
    3: (15.624, 0.8, 1.3, 0.265128),
}


def rows(d2, d6, d8, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (30.6645, 3.5, 1.6968),  # 1
        (INF, d2, None),
        (191.1413, 0.9, 1.6968),
        (12.5335, 2.4, None),
        (-25.3546, 0.9, 1.6968),  # 5
        (37.8426, d6, None),
        (25.7853, 1.9, 1.84666),
        (INF, d8, None),
        (INF, 1.5, None),
        (10.7102, 4.806, 1.7725),  # 10
        (-14.9416, 0.25, None),
        (-9.6854, 2.0698, 1.84666),
        (9.6854, 1.1163, None),
        (25.2106, 4.1184, 1.85026),
        (-10.1394, 4.0, None),  # 15
        (INF, 9.4, 1.51633),
        (INF, 5.1, 1.54771),
        (INF, 0.9, None),
        (INF, 0.7, 1.51633),
        (INF, 0.31, None),  # 20
        (INF, 0.6, 1.48749),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4911540A/embodiment-3")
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
