"""Transfer lens of a cockpit display, 7 elements, f/0.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (1181.789, 4.673, 1.78472),  # 1
    (140.179, 29.17, None),
    (863.839, 30.167, 1.713),
    (-174.308, 156.665, None),
    (454.175, 6.275, 1.78472),  # 5
    (129.746, 62.697, 1.58913),
    (-254.457, 0.919, None),
    (178.588, 46.682, 1.58913),
    (-751.714, 186.082, None),
    (-99.114, 8.48, 1.58913),  # 10
    (-150.049, 33.213, None),
    (-99.114, 9.452, 1.58913),
    (-150.049, 161.059, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4350411A/example-2")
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
