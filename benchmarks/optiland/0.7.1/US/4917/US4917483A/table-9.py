"""Laser scanning lens, 6 elements, 100 to 70 mm, f/50. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d7, d13
    1: (2.67, 2.33, 123.564462),
    2: (12.33, 16.14, 100.099428),
}


def rows(d1, d7, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (-16.762, 2.17, 1.6),
        (-28.701, 1.33, None),
        (-41.74, 2.33, 1.6),
        (-23.835, 2.0, None),  # 5
        (-37.347, 2.67, 1.6),
        (-188.53, d7, None),
        (-194.24, 6.67, 1.65),
        (-50.758, 0.33, None),
        (3488.9, 10.0, 1.64),  # 10
        (-108.55, 0.29, None),
        (332.53, 10.0, 1.73),
        (-326.66, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4917483A/table-9")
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
print(json.dumps(out))
