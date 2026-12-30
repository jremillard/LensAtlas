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
    (23.316, 1.2, 1.84666),  # 1
    (13.619, 5.54, None),
    (135.368, 3.58, 1.68893),
    (-50.772, 0.2, None),
    (320.245, 1.2, 1.8042),  # 5
    (16.495, 2.68, None),
    (250.281, 1.2, 1.834),
    (30.699, 6.86, None),
    (362.91, 3.71, 1.63854),
    (-34.26, 2.68, None),  # 10
    (-17.44, 3.65, 1.48749),
    (-15.159, 8.5, None),
    (50.374, 3.3, 1.84666),
    (-629.486, 17.53, None),
    (-41.231, 3.2, 1.834),  # 15
    (33.695, 0.79, None),
    (73.862, 3.79, 1.48749),
    (-28.852, 7.22, None),
    (38.041, 5.7, 1.497),
    (-32.767, 0.2, None),  # 20
    (46.641, 1.2, 1.8061),
    (16.594, 7.02, 1.48749),
    (-105.802, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),  # 25
    (INF, 3.0, 1.48745),
    (INF, 0.6325289, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623304B2/table-1")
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
