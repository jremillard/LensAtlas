"""Camera lens, 7 elements, 1 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.84846, 0.11815, 1.7725),  # 1
    (6.16873, 0.00291, None),
    (0.56128, 0.08827, 1.7725),
    (0.88343, 0.03832, None),
    (1.70294, 0.04842, 1.62588),  # 5
    (0.35417, 0.32347, None),
    (-0.3635, 0.03293, 1.80518),
    (INF, 0.14446, 1.7725),
    (-0.59484, 0.00291, None),
    (-3.1515, 0.10072, 1.883),  # 10
    (-0.71025, 0.00291, None),
    (2.09424, 0.06198, 1.7725),
    (-5.3854, 0.705609, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4364643A/embodiment-1")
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
