"""Zoom lens for compact cameras, 4 elements, 26.03 to 49.79 mm, f/11.24 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9
    1: (2.17, 35.18328),
    2: (4.23, 19.44881),
    3: (6.48, 10.44799),
}


def rows(d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (11.08, 2.0, 1.589),  # 1
        (15.79, 3.24, None),
        (INF, 1.0, None),
        (-19.21, 4.03, 1.762),
        (-59.17, 0.3, None),  # 5
        (39.79, 5.08, 1.772),
        (-12.46, d7, None),
        (-9.64, 1.5, 1.772),
        (-50.43, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270867A/example-2")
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
