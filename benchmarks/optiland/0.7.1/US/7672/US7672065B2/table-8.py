"""Projection lens, 14 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (35.726, 1.4, 1.8061),  # 1
    (15.882, 4.44, None),
    (182.859, 2.52, 1.80518),
    (-61.465, 0.2, None),
    (187.732, 1.2, 1.8042),  # 5
    (15.304, 5.03, None),
    (-27.411, 2.17, 1.80518),
    (18.828, 8.5, 1.76182),
    (-28.142, 0.2, None),
    (462.242, 3.15, 1.801),  # 10
    (-54.392, 4.82, None),
    (-23.852, 4.45, 1.48749),
    (-18.669, 27.33, None),
    (-35.741, 2.64, 1.713),
    (-18.527, 1.64, None),  # 15
    (-15.366, 1.0, 1.8061),
    (24.889, 5.59, 1.59551),
    (-33.161, 0.2, None),
    (54.524, 6.29, 1.497),
    (-22.285, 0.2, None),  # 20
    (51.035, 1.2, 1.8061),
    (19.166, 6.27, 1.48749),
    (-197.696, 34.0, None),
    (35.0, 20.0, 1.5168),
    (INF, 0.63, None),  # 25
    (INF, 3.0, 1.48745),
    (INF, 0.6245229, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7672065B2/table-8")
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
