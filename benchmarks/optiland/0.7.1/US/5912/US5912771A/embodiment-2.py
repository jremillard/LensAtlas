"""Zoom lens, 9 elements, 4.61 to 13.2 mm, f/2.2 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.23  # no value depends on it

POSITIONS = {  # d2, d8, d18, d20
    1: (1.62, 11.99, 1.83, -0.0045518),
    2: (6.03, 5.81, 3.6, -0.007808612),
    3: (7.66, 1.16, 6.62, -0.01078309),
}


def rows(d2, d8, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (18.895, 3.36, 1.48749),  # 1
        (-8144.253, d2, None),
        (14.322, 1.0, 1.804),
        (4.263, 2.41, None),
        (-11.917, 0.9, 1.7725),  # 5
        (60.106, 0.1, None),
        (10.454, 1.85, 1.84666),
        (43.237, d8, None),
        (INF, 0.84, None),
        (23.595, 1.64, 1.804),  # 10
        (-17.139, 0.1, None),
        (6.845, 2.38, 1.58913),
        (-12.857, 1.0, 1.84666),
        (16.348, 2.38, None),
        (7.081, 1.0, 1.80518),  # 15
        (4.112, 1.33, None),
        (6.926, 1.97, 1.71736),
        (5026.014, d18, None),
        (INF, 3.3, 1.51823),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5912771A/embodiment-2")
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
