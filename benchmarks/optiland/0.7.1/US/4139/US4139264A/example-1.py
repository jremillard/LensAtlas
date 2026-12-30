"""Compact telephoto lens, f = 100 mm, F/4. Optiland 0.7.1.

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
    (29.87, 3.53, 1.51633),  # 1
    (215.57, 4.2, None),
    (-195.99, 1.03, 1.76182),
    (90.38, 0.05, None),
    (28.32, 3.27, 1.51633),  # 5
    (76.39, 16.58, None),
    (20.96, 1.75, 1.51874),
    (26.26, 14.8, None),
    (-13.39, 1.0, 1.762),
    (308.99, 2.06, 1.80518),  # 10
    (-26.98, 30.05912, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4139264A/example-1")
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
out["front_1_to_3"] = None  # this program cannot calculate it
out["front_1_to_4"] = None  # this program cannot calculate it
print(json.dumps(out))
