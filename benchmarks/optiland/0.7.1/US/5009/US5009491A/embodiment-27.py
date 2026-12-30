"""Zoom lens, 12 elements, 9.75 to 28 mm, f/0.97 to 1.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d11, d22
    1: (29.673, 1.9, 0.9933401),
    2: (15.028, 9.943, 0.9933161),
    3: (2.4, 29.858, 0.9937454),
}


def rows(d5, d11, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (151.072, 1.2, 1.7725),  # 1
        (64.402, 1.5, None),
        (-80.021, 1.2, 1.7725),
        (20.318, 2.9, 1.84666),
        (51.533, d5, None),  # 5
        (118.331, 3.8, 1.7725),
        (-26.118, 1.2, 1.84666),
        (-48.623, 0.1, None),
        (38.174, 1.2, 1.80518),
        (20.011, 3.9, 1.7725),  # 10
        (INF, d11, None),
        (INF, 1.5, None),
        (11.13, 5.0, 1.7725),
        (11.851, 2.9, None),
        (-27.066, 1.6, 1.7552),  # 15
        (11.288, 2.1, None),
        (-1596.042, 2.2, 1.7725),
        (-15.84, 0.1, None),
        (15.351, 3.35, 1.7725),
        (-38.647, 2.72, None),  # 20
        (INF, 4.9, 1.53996),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-27")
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
