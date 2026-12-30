"""Zoom lens, 15 elements, 100 to 300 mm, f/5.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d14, d25
    1: (5.5063, 38.4072, 10.0201, 80.035833),
    2: (47.4063, 20.8317, 6.6455, 80.031152),
    3: (61.2863, 3.3863, 17.1509, 80.021823),
}


def rows(d6, d11, d14, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (138.367, 2.95, 1.76182),  # 1
        (89.272, 0.04, None),
        (87.827, 7.86, 1.43387),
        (-377.237, 0.2, None),
        (105.007, 4.92, 1.48749),  # 5
        (1667.581, d6, None),
        (-300.275, 1.42, 1.6968),
        (53.985, 4.49, None),
        (-53.581, 1.42, 1.6968),
        (53.649, 3.41, 1.84666),  # 10
        (-31457.102, d11, None),
        (102.463, 5.36, 1.51742),
        (-32.436, 2.26, 1.80518),
        (-58.526, d14, None),
        (23.486, 7.86, 1.55963),  # 15
        (-271.472, 1.97, 1.7725),
        (91.173, 1.18, None),
        (35.431, 2.46, 1.834),
        (14.363, 6.68, 1.60729),
        (43.732, 7.85, None),  # 20
        (260.534, 2.69, 1.57501),
        (-42.597, 2.93, None),
        (-21.314, 1.62, 1.816),
        (28.523, 4.85, 1.5927),
        (-48.082, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4659189A/example-2")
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
