"""Projection lens, 14 elements, 15.96 mm, f/2.29. Optiland 0.7.1.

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
    (41.354, 3.61, 1.62041),  # 1
    (262.482, 0.2, None),
    (36.681, 1.23, 1.8042),
    (11.607, 4.41, None),
    (58.769, 1.24, 1.7725),  # 5
    (18.259, 3.87, None),
    (-29.318, 4.0, 1.8061),
    (14.644, 8.2, 1.744),
    (-28.264, 0.88, None),
    (-706.626, 3.87, 1.80518),  # 10
    (-50.764, 7.8, None),
    (-19.287, 3.25, 1.5168),
    (-16.804, 21.43, None),
    (107.312, 4.0, 1.5168),
    (-25.637, 1.87, None),  # 15
    (-19.207, 1.25, 1.7725),
    (20.914, 5.93, 1.5168),
    (-35.122, 1.05, None),
    (41.129, 6.56, 1.48749),
    (-23.412, 0.21, None),  # 20
    (49.549, 1.49, 1.8061),
    (15.895, 7.95, 1.5168),
    (-624.138, 34.62, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),  # 25
    (INF, 3.0, 1.48745),
    (INF, 0.6312538, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619833B2/table-6")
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
