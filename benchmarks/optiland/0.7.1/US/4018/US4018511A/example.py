"""Wide-angle lens, 7 elements, 100 mm. Optiland 0.7.1.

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
    (161.15, 6.15, 1.60738),  # 1
    (72.55, 19.93, None),
    (186.64, 10.5, 1.713),
    (-402.24, 0.59, None),
    (1834.76, 6.41, 1.56873),  # 5
    (49.54, 14.12, None),
    (65.07, 30.23, 1.79952),
    (-362.02, 18.91, None),
    (-69.86, 7.23, 1.80518),
    (152.0, 6.69, None),  # 10
    (-235.1, 11.4, 1.734),
    (-60.16, 2.0, None),
    (381.07, 12.45, 1.64),
    (-105.28, 115.4233, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4018511A/example")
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
