"""Zoom lens, 7 elements, 8.15 to 23.5 mm, f/2.8 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.41  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (13.92, 7.73, -0.039221),
    2: (6.62, 12.48, -0.068798),
    3: (2.5, 20.2, -0.126658),
}


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (13.118, 0.8, 1.83481),  # 1
        (5.874, 1.73, None),
        (-80.165, 0.8, 1.834),
        (13.226, 0.6, None),
        (10.2, 1.55, 1.80518),  # 5
        (68.846, d6, None),
        (10.249, 1.93, 1.51633),
        (-29.528, 0.1, None),
        (6.324, 2.57, 1.6968),
        (-11.976, 1.73, 1.834),  # 10
        (4.259, 0.47, None),
        (8.855, 1.46, 1.6228),
        (236.875, d13, None),
        (INF, 5.0, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5155629A/example-2")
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
