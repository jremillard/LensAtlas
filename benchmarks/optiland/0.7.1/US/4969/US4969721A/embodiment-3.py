"""Zoom lens, 11 elements, 9.27 to 52.38 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d10, d12, d26
    1: (0.6, 0.8, 29.944, 0.235496),
    2: (17.883, 5.594, 7.867, 0.235305),
    3: (29.244, 0.8, 1.3, 0.235322),
}


def rows(d5, d10, d12, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (126.1022, 1.5, 1.80518),  # 1
        (48.506, 4.5, 1.60311),
        (-310.3639, 0.15, None),
        (36.22, 3.8, 1.6968),
        (137.5296, d5, None),  # 5
        (80.229, 0.9, 1.834),
        (13.9236, 2.8, None),
        (-23.8032, 0.9, 1.6968),
        (15.0, 2.3, 1.69895),
        (61.324, d10, None),  # 10
        (55.7543, 1.7, 1.84666),
        (-155.1359, d12, None),
        (INF, 1.5, None),
        (11.8785, 10.0865, 1.8061),
        (-70.5443, 0.5, None),  # 15
        (-14.9386, 1.0, 1.84666),
        (13.0264, 0.7, None),
        (57.8903, 3.2, 1.6968),
        (-16.5053, 0.15, None),
        (19.5419, 2.3, 1.72342),  # 20
        (-1097.4735, 4.0, None),
        (INF, 10.1, 1.51633),
        (INF, 5.1, 1.54771),
        (INF, 1.21, None),
        (INF, 0.6, 1.48749),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4969721A/embodiment-3")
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
