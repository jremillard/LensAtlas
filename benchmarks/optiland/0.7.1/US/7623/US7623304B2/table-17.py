"""Projection lens, 12 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (40.942, 1.2, 1.8042),  # 1
    (15.297, 5.22, None),
    (-380.238, 3.18, 1.8061),
    (-39.46, 0.2, None),
    (119.368, 1.2, 1.8042),  # 5
    (15.948, 12.15, None),
    (-370.445, 2.72, 1.68893),
    (-49.85, 2.21, None),
    (-20.331, 3.65, 1.48749),
    (-15.732, 15.6, None),  # 10
    (41.323, 2.38, 1.84666),
    (130.811, 6.82, None),
    (-23.565, 1.2, 1.7433),
    (20.969, 7.34, 1.5168),
    (-29.229, 0.2, None),  # 15
    (36.976, 6.34, 1.497),
    (-27.352, 0.2, None),
    (39.53, 1.28, 1.84666),
    (20.523, 1.53, None),
    (34.524, 3.56, 1.5168),  # 20
    (-31362.788, 34.0, None),
    (35.0, 20.0, 1.5168),
    (INF, 0.63, None),
    (INF, 3.0, 1.48745),
    (INF, 0.6308059, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623304B2/table-17")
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
