"""Projection lens, 13 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (25.98, 1.2, 1.834),  # 1
    (13.482, 6.38, None),
    (-130.826, 3.18, 1.834),
    (-36.605, 0.2, None),
    (-196.491, 1.2, 1.8042),  # 5
    (21.131, 2.28, None),
    (236.371, 2.78, 1.84666),
    (31.509, 6.41, None),
    (1282.571, 3.97, 1.713),
    (-33.675, 2.91, None),  # 10
    (-18.143, 3.98, 1.48749),
    (-15.82, 0.2, None),
    (54.974, 4.0, 1.84666),
    (1357.46, 26.83, None),
    (-37.349, 1.2, 1.8042),  # 15
    (21.968, 5.12, 1.48749),
    (-29.35, 6.64, None),
    (41.567, 5.83, 1.48749),
    (-29.086, 0.2, None),
    (39.912, 1.2, 1.8061),  # 20
    (16.339, 6.93, 1.48749),
    (-157.065, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (INF, 3.0, 1.48745),  # 25
    (INF, 0.638727, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623304B2/table-9")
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
