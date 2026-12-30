"""Camera lens, 6 elements, 250 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (67.02575, 13.06824, 1.64126),  # 1
    (-143.39065, 8.57622, 1.75106),
    (175.1994, 62.26196, None),
    (37.7086, 5.42395, 1.49799),
    (31.05629, 27.63379, None),  # 5
    (-31.68006, 2.24995, 1.53889),
    (-61.11344, 39.89184, None),
    (-107.10047, 10.25952, 1.78177),
    (-64.59962, 7.24256, None),
    (-207.07091, 3.17446, 1.77564),  # 10
    (-110.18753, 88.496667, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4189214A/table-1")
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
