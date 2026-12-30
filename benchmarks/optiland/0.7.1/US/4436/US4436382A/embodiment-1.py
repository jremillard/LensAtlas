"""Camera lens, 11 elements, 1 mm, f/3.6. Optiland 0.7.1.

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
    (2.0262, 0.3833, 1.48749),  # 1
    (4.9948, 0.0048, None),
    (1.0052, 0.0605, 1.788),
    (0.6688, 0.3712, None),
    (2.7154, 0.0484, 1.788),  # 5
    (0.7346, 0.2421, None),
    (36.3424, 0.121, 1.72916),
    (-4.6046, 0.0048, None),
    (1.0454, 0.0484, 1.6425),
    (0.5394, 0.2017, None),  # 10
    (INF, 0.0484, 1.51633),
    (INF, 0.0202, None),
    (1.1554, 0.0403, 1.72),
    (0.5717, 0.4236, 1.64769),
    (-1.0499, 0.0807, None),  # 15
    (-2.2593, 0.4236, 1.72342),
    (-0.5011, 0.0484, 1.80518),
    (2.4512, 0.0403, None),
    (-3.2693, 0.1412, 1.56965),
    (-0.7181, 0.0048, None),  # 20
    (-9.516, 0.1009, 1.60311),
    (-1.3603, 1.952317, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4436382A/embodiment-1")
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
