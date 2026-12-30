"""Zoom lens, 11 elements, 20.32 to 30.536 mm, f/2.1 to 3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d21
    1: (18.528, 14.46045),
    2: (2.645, 20.84233),
}


def rows(d6, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (40.651, 1.5, 1.7725),  # 1
        (16.057, 4.862, None),
        (18.37, 2.147, 1.7552),
        (32.299, 1.424, None),
        (-105.48, 2.3, 1.6779),  # 5
        (82.414, d6, None),
        (298.418, 1.5, 1.7552),
        (45.133, 2.873, 1.6779),
        (-47.348, 0.368, None),
        (30.481, 2.133, 1.744),  # 10
        (73.788, 0.2, None),
        (14.313, 5.444, 1.713),
        (70.262, 1.774, None),
        (341.054, 1.4, 1.80518),
        (13.841, 1.412, None),  # 15
        (24.283, 1.4, 1.7552),
        (12.1, 3.603, None),
        (20.8, 5.666, 1.8061),
        (-31.543, 0.635, None),
        (-18.071, 2.0, 1.62004),  # 20
        (-31.909, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4889416A/example-3")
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
