"""Telephoto lens, 11 elements, 1000 mm, f/8. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (INF, 10.17, 1.51633),  # 1
    (-539.608, 0.85, None),
    (739.446, 13.55, 1.497),
    (-296.322, 17.17, None),
    (-244.099, 7.2, 1.7859),  # 5
    (1835.354, 0.8, None),
    (230.501, 13.55, 1.497),
    (-865.932, 195.83, None),
    (66.444, 6.27, 1.51118),
    (250.644, 1.57, None),  # 10
    (190.853, 3.39, 1.7725),
    (48.203, 6.35, 1.51454),
    (81.976, 26.74, None),
    (103.117, 4.02, 1.76182),
    (144.59, 2.61, 1.734),  # 15
    (88.487, 16.89, None),
    (283.685, 3.39, 1.76182),
    (-1192.869, 2.28, 1.734),
    (115.612, 259.134835, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4468099A/example-6")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
