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
    (24.637, 1.2, 1.80518),  # 1
    (13.817, 5.58, None),
    (227.218, 3.47, 1.69895),
    (-48.099, 0.2, None),
    (794.448, 1.2, 1.8042),  # 5
    (17.529, 2.48, None),
    (177.769, 1.2, 1.8042),
    (29.046, 7.3, None),
    (386.847, 3.98, 1.56883),
    (-30.317, 2.47, None),  # 10
    (-17.338, 3.49, 1.48749),
    (-15.381, 9.11, None),
    (52.31, 3.15, 1.80518),
    (-6028.067, 18.21, None),
    (-59.436, 6.68, 1.8061),  # 15
    (23.333, 5.17, 1.48749),
    (-37.431, 5.71, None),
    (33.512, 5.55, 1.48749),
    (-40.338, 1.2, None),
    (39.729, 1.2, 1.80518),  # 20
    (20.288, 1.01, None),
    (27.6, 4.73, 1.48749),
    (-151.166, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),  # 25
    (INF, 3.0, 1.48745),
    (INF, 0.6328308, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623304B2/table-18")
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
