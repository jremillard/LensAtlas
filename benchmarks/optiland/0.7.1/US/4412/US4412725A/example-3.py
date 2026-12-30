"""Zoom lens, 8 elements, 20.5 to 39 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # d6, d16
    1: (38.41, 23.488052),
    2: (17.29, 27.507802),
    3: (1.0, 33.40577),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (211.464, 5.25, 1.741),  # 1
        (28.909, 7.78, None),
        (203.911, 1.28, 1.6968),
        (112.942, 0.72, None),
        (38.33, 3.27, 1.80518),  # 5
        (53.0, d6, None),
        (34.28, 5.02, 1.755),
        (-103.398, 0.1, None),
        (19.175, 3.28, 1.72916),
        (47.4, 2.38, None),  # 10
        (-73.4, 5.78, 1.80518),
        (15.658, 2.05, None),
        (224.007, 2.19, 1.883),
        (-24.846, 1.85, None),
        (-10.968, 1.78, 1.883),  # 15
        (-11.533, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4412725A/example-3")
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
