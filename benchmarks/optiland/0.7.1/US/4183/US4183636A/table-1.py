"""Projection zoom lens 1.9x for film, front lens group can be shifted (8 lenses). Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d9
    1: (0.08, 2.425),
    2: (1.021, 1.484),
    3: (1.962, 0.543),
}


def rows(d5, d9):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (5.114, 0.1, 1.805),  # 1
        (2.687, 0.02, None),
        (2.7, 0.399, 1.691),
        (-68.78, 0.086, None),
        (INF, d5, None),  # 5
        (-5.02, 0.066, 1.522),
        (1.237, 0.02, None),
        (1.249, 0.14, 1.722),
        (1.801, d9, None),
        (1.434, 0.239, 1.603),  # 10
        (-5.991, 0.007, None),
        (0.788, 0.322, 1.641),
        (3.784, 0.126, None),
        (-4.646, 0.386, 1.805),
        (0.422, 0.193, None),  # 15
        (0.714, 0.199, 1.784),
        (-1.768, 0.4345537, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4183636A/table-1")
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
