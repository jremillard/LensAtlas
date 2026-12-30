"""Zoom lens, 13 elements, 9.228 to 43.805 mm, f/1.26 to 1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d10, d13, d24
    1: (1.495, 20.591, 14.215, 9.091798),
    2: (14.229, 14.76, 7.313, 9.091666),
    3: (20.085, 2.029, 14.187, 9.091786),
}


def rows(d5, d10, d13, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (84.146, 2.0, 1.80518),  # 1
        (35.583, 7.87, 1.58913),
        (-103.996, 0.1, None),
        (27.917, 4.07, 1.58913),
        (95.165, d5, None),  # 5
        (363.049, 0.9, 1.6935),
        (12.195, 2.61, None),
        (-16.671, 0.9, 1.6935),
        (13.785, 2.79, 1.80518),
        (-7680.848, d10, None),  # 10
        (47.713, 5.14, 1.62374),
        (-16.242, 0.9, 1.80518),
        (-35.945, d13, None),
        (INF, 1.68, None),
        (17.896, 3.85, 1.834),  # 15
        (176.591, 3.22, None),
        (-23.005, 3.01, 1.92286),
        (74.537, 3.08, None),
        (100.572, 4.52, 1.65844),
        (-19.1, 0.21, None),  # 20
        (18.186, 3.77, 1.67),
        (-58.998, 1.75, None),
        (-17.527, 0.8, 1.7552),
        (-75.122, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4368954A/example-2")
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
out["f_IV"] = None  # this program cannot calculate it
print(json.dumps(out))
