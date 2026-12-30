"""Zoom lens, 10 elements, 6.15 to 17.5 mm, f/2.1 to 2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10, d20, d22
    1: (2.3, 20.47, 2.01, 4.8e-05),
    2: (10.12, 8.58, 6.09, -0.010223),
    3: (11.22, 3.02, 10.54, -0.012886),
}


def rows(d4, d10, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (28.795, 1.4, 1.80518),  # 1
        (20.91, 0.45, None),
        (31.73, 2.69, 1.6968),
        (-135.229, d4, None),
        (45.427, 1.0, 1.83481),  # 5
        (6.656, 2.72, None),
        (-20.299, 0.9, 1.7725),
        (44.075, 1.11, None),
        (17.912, 2.4, 1.84666),
        (-357.973, d10, None),  # 10
        (-311.568, 2.02, 1.804),
        (-23.121, 0.1, None),
        (15.462, 2.63, 1.7725),
        (-77.216, 0.49, None),
        (-25.865, 1.1, 1.80518),  # 15
        (127.915, 3.67, None),
        (33.345, 1.0, 1.84666),
        (10.55, 0.55, None),
        (18.179, 2.6, 1.6968),
        (-15.998, d20, None),  # 20
        (INF, 16.2, 1.49782),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543969A/lens-table-1")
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
