"""Wide angle lens, 5 elements, 1.68 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 8  # not given in the patent
EPD = 0.084  # no value depends on it

ROWS = [  # radius, thickness, index
    (16.123, 1.1, 1.83964),  # 1
    (4.491, 3.5, None),
    (-10.325, 0.9, 1.56605),
    (3.104, 3.3, None),
    (6.556, 2.8, 1.69661),  # 5
    (-13.96, 2.2, None),
    (8.606, 2.0, 1.80645),
    (-4.511, 0.1, None),
    (-3.382, 0.8, 1.92771),
    (-5.102, 0.0, None),  # 10
    (INF, 4.5, 1.51825),
    (INF, 1.892393, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5933286A/embodiment-6")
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
out["bf_air"] = None  # this program cannot calculate it
print(json.dumps(out))
