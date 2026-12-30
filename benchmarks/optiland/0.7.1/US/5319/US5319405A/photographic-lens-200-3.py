"""Zoom lens, 7 elements, 7.52 to 12.15 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.38  # no value depends on it

POSITIONS = {  # d2, d6, d8, d17
    1: (14.34, 2.15, 5.0, 1.856072),
    2: (6.1, 7.65, 3.0, 1.855906),
    3: (1.0, 13.15, 1.0, 1.855762),
}


def rows(d2, d6, d8, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-45.0, 1.8, 1.6968),  # 1
        (91.13, d2, None),
        (80.0, 3.0, 1.6968),
        (-70.0, 0.2, None),
        (55.0, 3.0, 1.6968),  # 5
        (-71.21, d6, None),
        (-35.0, 1.8, 1.51633),
        (46.41, d8, None),
        (INF, 0.9, None),
        (6.8, 1.72, 1.7725),  # 10
        (INF, 0.97, None),
        (-11.66, 0.97, 1.80518),
        (9.72, 0.49, None),
        (16.52, 1.94, 1.834),
        (-8.36, 0.97, None),  # 15
        (INF, 5.83, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5319405A/photographic-lens-200-3")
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
