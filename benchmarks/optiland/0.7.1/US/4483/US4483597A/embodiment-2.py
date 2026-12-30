"""Telephoto lens, 7 elements, 100 mm. Optiland 0.7.1.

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
    (62.787, 6.3968, 1.497),  # 1
    (254.7626, 0.7094, None),
    (64.3102, 3.1946, 1.68893),
    (44.3243, 2.3998, None),
    (39.0266, 7.995, 1.497),  # 5
    (163.6161, 18.0051, None),
    (24.8172, 5.2013, 1.55963),
    (57.6824, 6.0029, None),
    (224.0323, 1.9998, 1.6398),
    (17.1727, 6.6011, None),  # 10
    (-35.4438, 2.0028, 1.55963),
    (-86.1376, 9.2005, None),
    (81.8924, 3.2006, 1.79952),
    (-68.01, 34.800506, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4483597A/embodiment-2")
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
