"""Anamorphic attachment with a basic lens, 2 times. Optiland 0.7.1.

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
    (394.285, 15.291, 1.78831),  # 1
    (-331.901, 6.116, 1.78472),
    (INF, 96.425, None),
    (INF, 10.92, 1.78472),
    (-257.733, 4.16, 1.78831),  # 5
    (313.35, 4.6, None),
    (INF, 4.255, 1.78831),
    (INF, 10.5, 1.78472),
    (INF, 57.78, None),
    (INF, 3.255, 1.78472),  # 10
    (INF, 7.44, 1.78831),
    (INF, 49.8, None),
    (51.68, 18.9, 1.5168),
    (INF, 86.56936, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5184880A/example-3")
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
out["f_y"] = focal_length(lens)
out["f_x"] = None  # this program cannot calculate it
print(json.dumps(out))
