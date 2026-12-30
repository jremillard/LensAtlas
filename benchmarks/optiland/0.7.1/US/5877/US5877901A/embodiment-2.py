"""Zoom lens, 11 elements, 1.65 to 3.11 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.082  # no value depends on it

POSITIONS = {  # d7, d12, d23
    1: (18.97, 1.62, 0.003769),
    2: (8.68, 5.5, 0.004988),
    3: (3.54, 9.16, 0.005828),
}


def rows(d7, d12, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (75.664, 1.0, 1.7725),  # 1
        (8.053, 5.71, None),
        (-312.625, 1.73, 1.60311),
        (28.045, 2.91, None),
        (-15.775, 1.93, 1.804),  # 5
        (8.704, 7.06, 1.72151),
        (-21.013, d7, None),
        (-28.537, 7.6, 1.70154),
        (-10.346, 1.2, 1.84666),
        (-17.703, 0.1, None),  # 10
        (23.358, 2.51, 1.7725),
        (-100.531, d12, None),
        (INF, 0.5, 1.51633),
        (INF, 1.7, None),
        (-16.417, 2.7, 1.84666),  # 15
        (9.452, 3.8, 1.64769),
        (-42.359, 0.1, None),
        (27.924, 4.72, 1.6968),
        (-18.319, 0.1, None),
        (11.093, 3.01, 1.7725),  # 20
        (27.64, 5.58, None),
        (INF, 3.5, 1.49782),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5877901A/embodiment-2")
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
