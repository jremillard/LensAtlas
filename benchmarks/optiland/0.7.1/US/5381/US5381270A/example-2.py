"""Zoom lens, 8 elements, 36 to 68 mm, f/3.95 to 7.47. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (9.23, 10.803097),
    2: (5.84, 22.873671),
    3: (3.53, 38.430866),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (17.201, 2.03, 1.67003),  # 1
        (37.105, 1.23, None),
        (-15.691, 0.8, 1.7725),
        (-125.886, 2.53, None),
        (-696.293, 0.8, 1.834),  # 5
        (12.401, 3.1, 1.56883),
        (-19.478, 0.2, None),
        (23.322, 2.73, 1.5168),
        (-18.118, d9, None),
        (-316.241, 3.35, 1.5927),  # 10
        (-14.946, 1.03, None),
        (-15.737, 1.2, 1.7725),
        (-285.375, 3.14, None),
        (-12.43, 1.3, 1.7725),
        (-47.86, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5381270A/example-2")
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
