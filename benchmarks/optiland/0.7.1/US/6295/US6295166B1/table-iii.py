"""Projection lens, 5 elements, 1 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.2944, 0.0925, 1.6204),  # 1
    (0.5476, 0.1559, None),
    (0.3868, 0.0817, 1.6204),
    (27.4476, 0.0591, None),
    (-0.2803, 0.0201, 1.8052),  # 5
    (0.4195, 0.1614, None),
    (-0.9157, 0.1038, 1.67),
    (-0.5622, 0.0023, None),
    (0.9271, 0.0722, 1.7015),
    (-0.7941, 0.054, None),  # 10
    (INF, 0.3557, 1.5163),
    (INF, 0.148058, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6295166B1/table-iii")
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
