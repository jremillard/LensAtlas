"""Zoom lens for a microfilm projector, 114 to 79.6 mm, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15, d17
    1: (2.0, 2.5, 94.198, 0.107639),
    2: (22.88, 28.213, 47.563, 0.104474),
    3: (32.682, 60.08, 5.9, 0.099058),
}


def rows(d4, d11, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (41.182, 2.2, 1.8061),  # 1
        (29.035, 6.283, None),
        (28.868, 3.5, 1.80518),
        (33.782, d4, None),
        (29.991, 5.5, 1.67),  # 5
        (253.349, 3.223, None),
        (-75.305, 8.0, 1.64769),
        (28.222, 2.814, None),
        (INF, 2.0, None),
        (62.888, 3.0, 1.67),  # 10
        (-49.135, d11, None),
        (-47.3, 4.238, 1.7433),
        (-33.749, 4.669, None),
        (-32.298, 2.868, 1.48749),
        (-123.192, d15, None),  # 15
        (INF, 3.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4938572A/table-1")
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
