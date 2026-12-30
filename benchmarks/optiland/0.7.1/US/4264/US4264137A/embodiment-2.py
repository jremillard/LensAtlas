"""Camera lens, 8 elements, 1 mm. Optiland 0.7.1.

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
    (1.59211, 0.1856, 1.62041),  # 1
    (3.44646, 0.0046, None),
    (0.90791, 0.0696, 1.6583),
    (0.38145, 0.2098, None),
    (1.08365, 0.0696, 1.713),  # 5
    (0.50032, 0.1132, None),
    (1.75845, 0.2251, 1.7552),
    (27.907, 0.007, None),
    (6.47938, 0.355, 1.61659),
    (-0.67563, 0.0743, None),  # 10
    (-1.03258, 0.2506, 1.84666),
    (2.69265, 0.051, None),
    (-3.14093, 0.0849, 1.618),
    (-0.71801, 0.007, None),
    (-8.39036, 0.1369, 1.618),  # 15
    (-0.94081, 1.748376, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4264137A/embodiment-2")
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
