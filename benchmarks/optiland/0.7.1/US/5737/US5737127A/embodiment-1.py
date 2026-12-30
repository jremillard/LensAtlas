"""Zoom lens, 22 elements, 8.29 to 414.27 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 25
EPD = 0.41  # no value depends on it

POSITIONS = {  # d8, d15, d24, d43
    1: (5.19, 271.41, 4.88, 21.62384),
    2: (177.57, 40.25, 63.66, 21.61802),
    3: (187.93, 4.68, 88.87, 21.61214),
}


def rows(d8, d15, d24, d43):
    """Surfaces 1 to 43: radius, thickness, index."""
    return [
        (417.806, 4.4, 1.80517),  # 1
        (249.576, 1.57, None),
        (252.156, 27.0, 1.43387),
        (-2755.44, 0.25, None),
        (289.201, 20.5, 1.497),  # 5
        (5362.652, 0.25, None),
        (228.488, 16.5, 1.5924),
        (556.837, d8, None),
        (462.765, 2.1, 1.88299),
        (53.344, 10.0, None),  # 10
        (-119.742, 2.05, 1.83499),
        (152.374, 7.7, None),
        (-63.629, 2.1, 1.80236),
        (69.269, 13.51, 1.84665),
        (-103.884, d15, None),  # 15
        (-5186.084, 8.32, 1.56907),
        (-175.269, 0.2, None),
        (1144.3, 2.3, 1.84665),
        (117.761, 14.67, 1.497),
        (-134.742, 0.2, None),  # 20
        (126.662, 11.18, 1.43426),
        (-234.076, 0.2, None),
        (153.547, 9.3, 1.43426),
        (-520.991, d24, None),
        (INF, 9.5, None),  # 25
        (-64.259, 1.7, 1.72915),
        (30.471, 9.8, 1.84665),
        (194.374, 22.08, None),
        (-51.46, 6.12, 1.51728),
        (-69.343, 12.0, None),  # 30
        (-154.655, 2.0, 1.88299),
        (48.043, 2.0, None),
        (51.949, 10.6, 1.51728),
        (-69.186, 0.2, None),
        (303.779, 2.0, 1.80099),  # 35
        (51.526, 12.0, 1.51728),
        (-44.187, 0.2, None),
        (50.045, 2.0, 1.80517),
        (43.054, 9.4, 1.51728),
        (-154.266, 0.0, None),  # 40
        (INF, 33.0, 1.58267),
        (INF, 13.2, 1.51633),
        (INF, d43, None),  # 43
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5737127A/embodiment-1")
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
