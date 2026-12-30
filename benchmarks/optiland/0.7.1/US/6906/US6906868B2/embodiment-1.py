"""Zoom lens, 5 elements, 5.9 to 11 mm, f/3.5 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.3  # no value depends on it

POSITIONS = {  # d2, d10, d12
    1: (17.16, 3.0, 0.000801),
    2: (11.01, 4.45, -0.001701),
    3: (6.3, 6.51, 0.004936),
}


def rows(d2, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (24.171, 0.8, 1.755),  # 1
        (7.308, d2, None),
        (INF, 1.5, None),
        (7.33, 1.73, 1.804),
        (-104.489, 1.95, None),  # 5
        (5.255, 2.68, 1.48749),
        (-4.234, 0.88, 1.80518),
        (4.226, 2.02, None),
        (13.114, 1.81, 1.72825),
        (-14.339, d10, None),  # 10
        (INF, 1.0, 1.51633),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6906868B2/embodiment-1")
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
