"""Relay lens, 4 elements, 62.4 mm. Optiland 0.7.1.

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
DISTANCE = 15.9  # of the object

ROWS = [  # radius, thickness, index
    (62.65, 5.0, 1.713),  # 1
    (-55.46, 35.9, None),
    (14.01, 3.0, 1.62041),
    (53.0, 3.0, None),
    (-15.3, 1.5, 1.62588),  # 5
    (11.96, 4.8, None),
    (68.829, 4.0, 1.62041),
    (-12.394, 101.5709, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4449794A/embodiment-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
radius, thickness, index = ROWS[0]
out["front_lens"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)]))
out["rear_group"] = None  # this program cannot calculate it
print(json.dumps(out))
