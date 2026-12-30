"""Zoom lens, 16 elements, 6.13 to 35.2 mm, f/1.03 to 1.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d10, d12, d31
    1: (1.0, 17.578, 2.309, 4.235403),
    2: (10.29, 6.78, 3.817, 4.237469),
    3: (16.488, 2.6, 1.8, 4.242919),
}


def rows(d5, d10, d12, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (57.009, 1.4, 1.80518),  # 1
        (26.69, 7.45, 1.5168),
        (-138.664, 0.1, None),
        (25.402, 5.55, 1.691),
        (153.172, d5, None),  # 5
        (180.131, 0.8, 1.78881),
        (10.22, 3.05, None),
        (-13.265, 0.8, 1.717),
        (11.452, 3.4, 1.80518),
        (-218.82, d10, None),  # 10
        (-17.204, 0.8, 1.781),
        (-147.677, d12, None),
        (-42.238, 2.6, 1.713),
        (-18.197, 0.1, None),
        (41.755, 3.4, 1.713),  # 15
        (-41.755, 0.5, None),
        (INF, 6.0, 1.5168),
        (INF, 2.0, None),
        (INF, 3.0, None),
        (23.969, 3.7, 1.691),  # 20
        (-90.513, 2.2, None),
        (-17.118, 0.9, 1.80518),
        (-188.249, 5.2, None),
        (32.366, 3.9, 1.691),
        (-27.716, 0.1, None),  # 25
        (17.075, 0.9, 1.80518),
        (9.155, 1.9, None),
        (12.745, 3.3, 1.691),
        (-91.585, 4.0, None),
        (INF, 2.8, 1.5168),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4720181A/embodiment-6")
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
