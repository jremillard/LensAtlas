"""Zoom lens, 15 elements, 28.8 to 136 mm, f/3.6 to 8.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d20, d23, d29
    1: (40.92, 1.01, 16.34, 8.443567),
    2: (9.0, 6.13, 10.41, 38.932922),
    3: (1.0, 13.81, 1.5, 84.623383),
}


def rows(d8, d20, d23, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (93.04, 5.29, 1.64769),  # 1
        (321.48, 0.18, None),
        (40.5, 1.8, 1.8061),
        (28.18, 9.25, None),
        (946.05, 1.8, 1.7859),  # 5
        (26.25, 6.42, None),
        (29.7, 3.83, 1.68893),
        (53.16, d8, None),
        (53.25, 2.32, 1.51633),
        (1346.96, 0.1, None),  # 10
        (25.57, 3.84, 1.51633),
        (137.49, 0.1, None),
        (21.77, 3.71, 1.51633),
        (64.43, 1.87, None),
        (INF, 1.85, None),  # 15
        (-79.86, 2.19, 1.8061),
        (-34.31, 1.0, 1.72342),
        (18.5, 1.94, None),
        (211.12, 3.3, 1.56384),
        (-29.81, d20, None),  # 20
        (60.06, 2.13, 1.53172),
        (-62.32, 1.0, 1.834),
        (-347.29, d23, None),
        (127.97, 5.19, 1.63636),
        (-28.85, 0.92, None),  # 25
        (-30.06, 1.2, 1.7859),
        (-330.78, 4.01, None),
        (-36.44, 1.0, 1.7725),
        (-156.14, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5111338A/example-2")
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
