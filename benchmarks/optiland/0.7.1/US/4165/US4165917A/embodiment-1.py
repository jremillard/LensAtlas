"""Endoscope objective, 5 elements, 2.197 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.11  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.31, 1.51633),  # 1
    (INF, 0.55, None),
    (INF, 0.44, 1.78831),
    (0.855, 0.4, None),
    (-8.242, 0.8, 1.691),  # 5
    (3.001, 6.002, 1.62588),
    (-3.001, 0.4, None),
    (14.319, 2.0, 1.62041),
    (-2.382, 0.5, 1.78472),
    (-9.65, 11.62464, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4165917A/embodiment-1")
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
