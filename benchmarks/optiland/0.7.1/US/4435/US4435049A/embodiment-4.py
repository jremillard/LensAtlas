"""Camera lens, 7 elements, 1 mm, f/2. Optiland 0.7.1.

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
    (0.6432, 0.0777, 1.617),  # 1
    (3.2824, 0.004, None),
    (0.4558, 0.0562, 1.497),
    (0.8887, 0.0064, None),
    (0.3815, 0.1126, 1.617),  # 5
    (0.456, 0.0433, None),
    (0.6894, 0.0198, 1.7552),
    (0.2287, 0.2242, None),
    (-0.3764, 0.0541, 1.5814),
    (0.6081, 0.0811, 1.744),  # 10
    (-0.5896, 0.0063, None),
    (1.9728, 0.0417, 1.744),
    (-1.2335, 0.432951, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4435049A/embodiment-4")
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
