"""Zoom lens, 13 elements, 1 to 5.7 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (0.17, 2.56, 0.14, 0.926279),
    2: (1.75, 0.59, 0.52, 0.930805),
    3: (2.38, 0.27, 0.22, 0.920764),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (9.608, 0.159, 1.80518),  # 1
        (3.803, 0.736, 1.51633),
        (-8.834, 0.027, None),
        (2.927, 0.43, 1.63854),
        (9.488, d5, None),  # 5
        (10.307, 0.111, 1.6968),
        (1.175, 0.34, None),
        (-1.6, 0.111, 1.6968),
        (1.6, 0.333, 1.84666),
        (INF, d10, None),  # 10
        (-3.205, 0.111, 1.7725),
        (-63.136, d12, None),
        (6.73, 0.277, 1.67003),
        (-2.996, 0.458, None),
        (INF, 0.347, None),  # 15
        (3.796, 0.333, 1.71999),
        (-5.034, 0.116, None),
        (-2.009, 0.111, 1.80518),
        (4359.769, 0.138, None),
        (3.804, 0.333, 1.63854),  # 20
        (-3.804, 0.971, None),
        (2.042, 0.111, 1.80518),
        (1.316, 0.083, None),
        (2.444, 0.333, 1.62374),
        (-4.739, 0.555, None),  # 25
        (INF, 0.833, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5056900A/example-1")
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
