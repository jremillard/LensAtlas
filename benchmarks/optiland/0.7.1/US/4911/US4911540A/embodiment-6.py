"""Zoom lens, 7 elements, 10 to 20 mm, f/2.7. Optiland 0.7.1.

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
    1: (0.6, 0.8, 11.155, 0.1625526),
    2: (5.732, 1.123, 5.7, 0.1621873),
    3: (10.455, 0.8, 1.3, 0.1625445),
}


def rows(d2, d6, d8, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (25.2347, 3.2, 1.6968),  # 1
        (INF, d2, None),
        (INF, 0.9, 1.6968),
        (10.2522, 2.1, None),
        (-23.26, 0.9, 1.49216),  # 5
        (15.1177, d6, None),
        (12.8008, 2.3, 1.58362),
        (INF, d8, None),
        (INF, 1.5, None),
        (10.8749, 2.4, 1.7725),  # 10
        (-21.2632, 0.25, None),
        (-10.4033, 3.9402, 1.84666),
        (10.4033, 0.3877, None),
        (17.5504, 2.5, 1.85026),
        (-9.8636, 4.0, None),  # 15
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
    lens = Optic("US4911540A/embodiment-6")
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
