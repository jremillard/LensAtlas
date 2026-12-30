"""Symmetric wide-angle copying lens, 140 mm F/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (2072.925, 2.5, 1.59551),  # 1
    (160.399, 0.2, None),
    (31.075, 7.0, 1.765),
    (58.629, 2.0, None),
    (33.894, 2.0, 1.683),  # 5
    (22.325, 3.0, None),
    (64.53, 3.1, 1.72),
    (98.811, 5.0, None),
    (INF, 5.0, None),
    (-98.811, 3.1, 1.72),  # 10
    (-64.53, 3.0, None),
    (-22.325, 2.0, 1.683),
    (-33.894, 2.0, None),
    (-58.629, 7.0, 1.765),
    (-31.075, 0.2, None),  # 15
    (-160.399, 2.5, 1.59551),
    (-2072.925, 256.394, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4981344A/example-7")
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
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
