"""Zoom lens, 14 elements, 75.99 to 291.99 mm, f/4.05 to 5.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d22, d26
    1: (4.0, 38.88, 4.0, 20.43, 19.05, 40.352525),
    2: (29.99, 24.09, 12.96, 13.0, 15.18, 57.472665),
    3: (59.0, 2.48, 28.08, 13.16, 2.99, 76.023648),
}


def rows(d5, d10, d16, d18, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (94.35, 2.8, 1.80518),  # 1
        (61.27, 7.3, 1.51633),
        (-757.11, 0.2, None),
        (313.6, 3.6, 1.48749),
        (-481.24, d5, None),  # 5
        (-114.27, 1.5, 1.7725),
        (146.02, 2.5, None),
        (-71.58, 1.5, 1.60311),
        (41.03, 3.3, 1.84666),
        (109.42, d10, None),  # 10
        (127.6, 3.6, 1.48749),
        (-84.87, 0.2, None),
        (42.12, 5.3, 1.51633),
        (-76.46, 1.5, 1.834),
        (1363.46, 2.0, None),  # 15
        (INF, d16, None),
        (-65.36, 2.5, 1.51633),
        (-78.94, d18, None),
        (76.31, 4.1, 1.6968),
        (-43.97, 1.7, None),  # 20
        (-38.11, 1.5, 1.84666),
        (-111.62, d22, None),
        (-58.91, 1.5, 1.7725),
        (35.27, 3.0, None),
        (44.47, 3.7, 1.74077),  # 25
        (-473.11, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124972A/example-3")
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
