"""Camera lens with exchangeable component, 9 elements, 58.5 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (30.446, 1.3, 1.80518),  # 1
    (19.238, 2.97, 1.60311),
    (33.002, 0.15, None),
    (15.577, 3.85, 1.6968),
    (41.822, 11.68, None),  # 5
    (-38.856, 2.0, 1.54869),
    (-9.395, 0.8, 1.6968),
    (31.732, 1.0, None),
    (38.382, 1.3, 1.5927),
    (15.718, 3.29, 1.7725),  # 10
    (-51.995, 6.25, None),
    (-9.8177, 1.7, 1.59551),
    (-13.56, 0.15, None),
    (178.137, 3.0, 1.6968),
    (-289.663, 18.6645, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4466707A/embodiment-1-longer")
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
