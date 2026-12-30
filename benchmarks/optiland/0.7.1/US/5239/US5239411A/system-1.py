"""Large eyepiece for both eyes in a night-vision periscope, f 40 mm, f/0.42, system 1. Optiland 0.7.1.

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
    (91.676, 27.873, 1.5168),  # 1
    (-93.116, 0.734, None),
    (-91.154, 3.41, 1.80518),
    (1581.437, 0.836, None),
    (74.086, 57.927, 1.80518),  # 5
    (INF, 0.294, None),
    (30.337, 18.201, 1.80318),
    (-53.147, 16.274, 1.84666),
    (INF, 1.802, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5239411A/system-1")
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
out["f20"] = focal_length(lens)
print(json.dumps(out))
