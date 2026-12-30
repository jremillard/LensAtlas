"""Projection lens, 14 elements, 15.95 mm, f/2.29. Optiland 0.7.1.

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
    (31.347, 1.2, 1.834),  # 1
    (15.21, 4.78, None),
    (191.532, 3.01, 1.80518),
    (-41.224, 0.2, None),
    (-95.223, 1.2, 1.7725),  # 5
    (14.94, 4.85, None),
    (-32.233, 1.4, 1.80518),
    (19.101, 7.67, 1.72342),
    (-33.224, 0.36, None),
    (599.879, 3.94, 1.80518),  # 10
    (-36.665, 4.33, None),
    (-20.869, 3.6, 1.5168),
    (-17.536, 29.28, None),
    (-211.059, 3.37, 1.5168),
    (-20.603, 2.28, None),  # 15
    (-16.124, 1.0, 1.8061),
    (21.068, 6.22, 1.59551),
    (-30.035, 0.2, None),
    (42.487, 6.64, 1.497),
    (-22.539, 0.2, None),  # 20
    (49.857, 1.2, 1.8061),
    (15.643, 7.32, 1.5168),
    (-223.858, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),  # 25
    (INF, 3.0, 1.48745),
    (INF, 0.6185031, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7672065B2/table-4")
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
