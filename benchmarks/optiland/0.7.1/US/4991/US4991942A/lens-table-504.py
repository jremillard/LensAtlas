"""Zoom lens, 11 elements, 11.22 to 34.28 mm, f/2 to 2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.56  # no value depends on it

POSITIONS = {  # d5, d11, d12, d22
    1: (1.4, 16.91, 5.63, 5.0),
    2: (8.98, 9.33, 3.59, 7.04),
    3: (16.56, 1.75, 1.58, 9.04),
}


def rows(d5, d11, d12, d22):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (98.08, 1.5, 1.80518),  # 1
        (44.27, 5.5, 1.51633),
        (-87.55, 0.2, None),
        (24.8, 3.2, 1.60311),
        (48.36, d5, None),  # 5
        (41.08, 1.2, 1.804),
        (13.79, 2.88, None),
        (-24.91, 1.0, 1.7725),
        (15.44, 1.65, None),
        (20.28, 2.6, 1.84666),  # 10
        (-1117.47, d11, None),
        (INF, d12, None),
        (30.9, 1.2, 1.7552),
        (16.34, 0.81, None),
        (34.86, 2.7, 1.7725),  # 15
        (-38.14, 0.15, None),
        (12.03, 3.1, 1.6968),
        (36.34, 2.72, None),
        (47.72, 3.0, 1.84666),
        (10.71, 1.4, None),  # 20
        (30.17, 4.0, 1.6968),
        (-20.37, d22, None),
        (INF, 7.3, 1.51633),
        (INF, 5.84, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4991942A/lens-table-504")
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
