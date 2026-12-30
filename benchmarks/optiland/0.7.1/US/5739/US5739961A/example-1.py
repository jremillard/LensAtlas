"""Zoom lens, 11 elements, 1 to 12.5 mm, f/1.85 to 2.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d17, d24
    1: (0.17, 4.44, 2.11, 1.026122),
    2: (2.92, 1.39, 1.31, 2.139513),
    3: (4.75, 0.26, 1.8, 0.9590353),
}


def rows(d6, d12, d17, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (15.449, 0.26, 1.84666),  # 1
        (6.09, 0.28, None),
        (9.215, 0.83, 1.6968),
        (-64.894, 0.04, None),
        (4.815, 0.96, 1.6968),  # 5
        (51.436, d6, None),
        (15.137, 0.17, 1.7725),
        (1.407, 0.63, None),
        (-4.105, 0.15, 1.72),
        (1.987, 0.17, None),  # 10
        (2.307, 0.48, 1.84666),
        (14.465, d12, None),
        (INF, 0.33, None),
        (6.786, 0.65, 1.58313),
        (-3.034, 0.11, None),  # 15
        (-2.251, 0.22, 1.60342),
        (-3.452, d17, None),
        (3.16, 0.17, 1.84666),
        (1.761, 0.74, 1.51633),
        (-6.35, 0.04, None),  # 20
        (51.743, 0.41, 1.48749),
        (-6.787, 1.09, None),
        (INF, 1.09, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5739961A/example-1")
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
