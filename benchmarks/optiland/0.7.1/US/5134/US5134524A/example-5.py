"""Zoom lens, 13 elements, 1 to 5.56 mm, f/1.8 to 2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d17, d25
    1: (0.1, 1.3, 0.67, 0.8972474),
    2: (1.84, 0.57, 0.49, 1.084707),
    3: (2.86, 0.14, 0.96, 0.6167325),
}


def rows(d5, d10, d17, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (9.35, 0.139, 1.80518),  # 1
        (3.616, 0.526, 1.51633),
        (-11.787, 0.021, None),
        (3.011, 0.354, 1.65844),
        (11.186, d5, None),  # 5
        (3.666, 0.086, 1.834),
        (0.772, 0.258, None),
        (-0.909, 0.086, 1.51835),
        (1.309, 0.247, 1.84666),
        (-5.468, d10, None),  # 10
        (INF, 0.14, None),
        (4.106, 0.311, 1.71299),
        (-1.894, 0.075, None),
        (-1.36, 0.086, 1.84666),
        (-2.814, 0.016, None),  # 15
        (1.578, 0.204, 1.51633),
        (2.884, d17, None),
        (3.806, 0.086, 1.80518),
        (1.644, 0.078, None),
        (5.784, 0.268, 1.62299),  # 20
        (-2.107, 0.016, None),
        (1.982, 0.258, 1.51633),
        (INF, 0.537, None),
        (INF, 0.645, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5134524A/example-5")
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
