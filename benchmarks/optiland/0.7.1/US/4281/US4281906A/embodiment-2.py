"""Zoom lens with 12.6 times range, long back focus, 2, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.47  # no value depends on it

POSITIONS = {  # d8, d15, d18, d31
    1: (0.75, 45.3729, 1.7472, 56.99454),
    2: (44.1841, 2.5235, 1.1625, 56.98458),
}


def rows(d8, d15, d18, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (705.47, 2.5, 1.80518),  # 1
        (90.71, 5.8, None),
        (528.96, 6.2, 1.497),
        (-189.48, 0.17, None),
        (103.4, 12.24, 1.43387),  # 5
        (-136.99, 0.17, None),
        (52.57, 10.34, 1.6968),
        (219.36, d8, None),
        (71.98, 1.0, 1.883),
        (17.87, 3.75, None),  # 10
        (-110.47, 0.8, 1.804),
        (78.62, 3.8, None),
        (-15.56, 1.0, 1.7725),
        (121.38, 3.52, 1.92286),
        (-31.11, d15, None),  # 15
        (-24.59, 0.9, 1.7725),
        (36.26, 4.3, 1.80518),
        (-269.5, d18, None),
        (INF, 2.84, None),
        (-176.46, 3.96, 1.7552),  # 20
        (-40.58, 0.17, None),
        (90.99, 10.86, 1.48749),
        (-23.6, 1.3, 1.834),
        (-54.3, 21.69, None),
        (-1049.55, 6.25, 1.60311),  # 25
        (-47.85, 0.17, None),
        (95.9, 1.65, 1.80518),
        (31.11, 9.07, 1.48749),
        (-220.14, 0.17, None),
        (41.33, 5.74, 1.48749),  # 30
        (208.11, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4281906A/embodiment-2")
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
print(json.dumps(out))
