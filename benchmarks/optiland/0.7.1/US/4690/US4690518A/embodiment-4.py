"""Wide angle copying lens, symmetric, 0.5 to 2 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (19.61, 5.016, 1.64),  # 1
    (31.987, 0.432, None),
    (18.058, 1.816, 1.72825),
    (13.622, 6.27, None),
    (-349.13, 1.6, 1.49831),  # 5
    (-224.809, 4.254, None),
    (224.809, 1.6, 1.49831),
    (349.13, 6.27, None),
    (-13.622, 1.816, 1.72825),
    (-18.058, 0.432, None),  # 10
    (-31.987, 5.016, 1.64),
    (-19.61, 80.38609, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4690518A/embodiment-4")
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
