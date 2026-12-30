"""Zoom lens, 12 elements, 1 to 7.6 mm, f/1.65 to 2.3. Optiland 0.7.1.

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
    1: (0.26, 2.67, 0.82, 1.257968),
    2: (2.21, 0.72, 0.42, 1.660877),
    3: (2.77, 0.17, 1.0, 1.063203),
}


def rows(d5, d10, d17, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (7.869, 0.138, 1.80518),  # 1
        (3.741, 0.759, 1.51633),
        (-12.767, 0.037, None),
        (3.112, 0.463, 1.60311),
        (11.504, d5, None),  # 5
        (9.688, 0.111, 1.6968),
        (1.091, 0.412, None),
        (-1.482, 0.111, 1.6968),
        (1.567, 0.333, 1.84666),
        (-13.469, d10, None),  # 10
        (INF, 0.208, None),
        (27.33, 0.463, 1.63854),
        (-2.14, 0.084, None),
        (-1.586, 0.111, 1.80518),
        (-2.89, 0.027, None),  # 15
        (2.389, 0.24, 1.51633),
        (8.012, d17, None),
        (5.617, 0.111, 1.84666),
        (2.449, 0.148, None),
        (14.25, 0.407, 1.60311),  # 20
        (-2.69, 0.027, None),
        (2.808, 0.37, 1.51633),
        (-11.298, 0.74, None),
        (INF, 0.74, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5341243A/example-1")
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
