"""Head-up display lens, 8 elements, f/1.104. Optiland 0.7.1.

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
    (171.49, 6.803, 1.48749),  # 1
    (846.481, 0.363, None),
    (125.746, 13.606, 1.48749),
    (-301.45, 3.628, None),
    (-201.061, 3.447, 1.80518),  # 5
    (-462.319, 87.076, None),
    (60.234, 19.955, 1.713),
    (-464.676, 0.363, None),
    (INF, 15.42, 1.80518),
    (INF, 6.794, 1.62096),  # 10
    (INF, 7.987, None),
    (-73.347, 1.814, 1.69895),
    (110.728, 3.131, None),
    (INF, 2.5, 1.62041),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4232943A/example-7")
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
