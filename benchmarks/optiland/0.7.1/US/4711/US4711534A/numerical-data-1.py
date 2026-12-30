"""Zoom lens, 8 elements, 29 to 67.5 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17
    1: (45.74, 38.30707),
    2: (30.18, 43.12961),
    3: (0.11, 64.82548),
}


def rows(d6, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (67.81, 1.9, 1.7725),  # 1
        (25.98, 7.81, None),
        (188.33, 1.7, 1.7725),
        (49.35, 4.69, None),
        (37.81, 3.3, 1.7552),  # 5
        (83.5, d6, None),
        (39.66, 3.13, 1.6968),
        (-226.9, 0.1, None),
        (26.77, 2.47, 1.64),
        (118.54, 1.7, None),  # 10
        (INF, 0.2, None),
        (28.08, 2.2, 1.60311),
        (31.43, 1.9, None),
        (-118.62, 5.44, 1.80518),
        (19.16, 4.84, None),  # 15
        (186.41, 2.79, 1.62588),
        (-31.51, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4711534A/numerical-data-1")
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
