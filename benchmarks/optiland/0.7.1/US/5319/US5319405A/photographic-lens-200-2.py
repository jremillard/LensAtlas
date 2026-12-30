"""Zoom lens, 7 elements, 7.5 to 15 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.37  # no value depends on it

POSITIONS = {  # d2, d6, d17
    1: (18.29, 2.28, 2.020655),
    2: (6.62, 11.21, 2.020587),
    3: (0.79, 20.14, 2.019877),
}


def rows(d2, d6, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-45.0, 1.8, 1.6968),  # 1
        (69.73, d2, None),
        (120.0, 3.0, 1.6968),
        (-60.0, 0.2, None),
        (50.0, 3.0, 1.6968),  # 5
        (-72.47, d6, None),
        (-35.0, 1.8, 1.51633),
        (46.41, 0.8, None),
        (INF, 0.99, None),
        (7.48, 1.9, 1.7725),  # 10
        (INF, 1.07, None),
        (-12.83, 1.07, 1.80518),
        (10.69, 0.53, None),
        (18.17, 2.14, 1.834),
        (-9.19, 1.07, None),  # 15
        (INF, 6.42, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5319405A/photographic-lens-200-2")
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
