"""Zoom lens, 10 elements, 9 to 27 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.45  # no value depends on it

POSITIONS = {  # d6, d10, d12, d29
    1: (0.719, 0.8, 15.063, 0.714851),
    2: (7.951, 1.683, 6.948, 0.714827),
    3: (13.624, 0.8, 2.158, 0.714747),
}


def rows(d6, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (56.4152, 1.2, 1.84666),  # 1
        (31.658, 0.16, None),
        (33.0169, 4.5, 1.6968),
        (1026.561, 0.15, None),
        (29.038, 3.6, 1.6968),  # 5
        (145.8291, d6, None),
        (45.6729, 0.9, 1.6968),
        (8.9724, 4.0, None),
        (-13.135, 0.9, 1.6968),
        (40.38, d10, None),  # 10
        (21.6314, 2.2, 1.84666),
        (-275.4637, d12, None),
        (INF, 3.5, None),
        (17.7187, 7.375, 1.834),
        (-53.8381, 0.6, None),  # 15
        (-14.9212, 7.1201, 1.84666),
        (23.4647, 0.5, None),
        (65.1755, 3.8, 1.6968),
        (-16.8916, 0.15, None),
        (21.9062, 4.2, 1.6968),  # 20
        (-42.6375, 5.0, None),
        (INF, 7.9, 1.51633),
        (INF, 5.1, 1.54771),
        (INF, 1.2, 1.51633),
        (INF, 0.9, None),  # 25
        (INF, 0.7, 1.51633),
        (INF, 0.31, None),
        (INF, 0.6, 1.48749),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906079A/embodiment-28")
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
