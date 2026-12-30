"""Zoom lens, 8 elements, 10 to 25 mm, f/2.7. Optiland 0.7.1.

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

POSITIONS = {  # d2, d6, d8, d24
    1: (0.6, 0.8, 16.845, 0.1320574),
    2: (9.009, 1.648, 7.588, 0.1319617),
    3: (16.145, 0.8, 1.3, 0.1320668),
}


def rows(d2, d6, d8, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (31.4963, 3.1, 1.6968),  # 1
        (INF, d2, None),
        (90.9077, 0.9, 1.6968),
        (12.225, 2.1, None),
        (-25.9153, 0.9, 1.6968),  # 5
        (34.6067, d6, None),
        (25.4759, 1.8, 1.84666),
        (INF, d8, None),
        (INF, 1.5, None),
        (12.1366, 5.0, 1.7725),  # 10
        (-17.8647, 0.25, None),
        (-11.8425, 1.0, 1.78472),
        (11.8425, 3.8357, None),
        (75.7918, 3.2, 1.7859),
        (-14.5977, 0.15, None),  # 15
        (53.2554, 2.2, 1.7859),
        (-72.7609, 4.6, None),
        (INF, 9.4, 1.51633),
        (INF, 5.1, 1.54771),
        (INF, 0.9, None),  # 20
        (INF, 0.7, 1.51633),
        (INF, 0.31, None),
        (INF, 0.6, 1.48749),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4911540A/embodiment-1")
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
