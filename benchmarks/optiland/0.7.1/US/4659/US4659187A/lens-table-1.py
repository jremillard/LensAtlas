"""Zoom lens, 14 elements, 1 to 5.95 mm, f/1.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (0.105, 3.65, 0.019, 1.32127),
    2: (2.81, 0.595, 0.369, 1.321675),
    3: (3.51, 0.239, 0.029, 1.320778),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (10.283, 0.19, 1.80518),  # 1
        (4.845, 0.98, 1.51633),
        (-14.68, 0.02, None),
        (4.321, 0.62, 1.49171),
        (28.962, d5, None),  # 5
        (-34.177, 0.1, 1.713),
        (2.164, 0.42, None),
        (-3.027, 0.1, 1.713),
        (1.903, 0.34, 1.80518),
        (30.018, d10, None),  # 10
        (-2.122, 0.12, 1.713),
        (-6.297, d12, None),
        (INF, 0.27, None),
        (9.767, 0.36, 1.691),
        (-2.818, 0.09, None),  # 15
        (2.911, 0.32, 1.60311),
        (-17.532, 0.02, None),
        (2.076, 0.36, 1.60311),
        (12.31, 0.11, None),
        (-5.198, 0.09, 1.80518),  # 20
        (4.627, 0.96, None),
        (47.401, 0.09, 1.80518),
        (1.797, 0.22, None),
        (5.734, 0.36, 1.60738),
        (-1.955, 0.02, None),  # 25
        (1.804, 0.27, 1.58875),
        (7.375, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4659187A/lens-table-1")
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
