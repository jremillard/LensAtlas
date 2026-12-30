"""Zoom lens, 10 elements, 100 to 195 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d20
    1: (78.43, 87.499577),
    2: (25.06, 115.645262),
    3: (0.43, 140.97569),
}


def rows(d6, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (156.344, 4.27, 1.834),  # 1
        (56.516, 14.27, None),
        (-393.706, 3.05, 1.50048),
        (390.567, 1.78, None),
        (78.629, 7.56, 1.80518),  # 5
        (164.075, d6, None),
        (72.444, 6.95, 1.67),
        (1026.876, 0.12, None),
        (42.68, 10.84, 1.7725),
        (96.602, 3.95, None),  # 10
        (196.755, 6.15, 1.80518),
        (31.451, 9.51, None),
        (55.109, 6.3, 1.6172),
        (307.171, 7.67, None),
        (-36212.899, 5.24, 1.59551),  # 15
        (-46.988, 1.91, None),
        (-44.294, 2.44, 1.6968),
        (43.651, 1.44, None),
        (50.073, 5.49, 1.62041),
        (-170.978, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4168110A/example-1")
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
