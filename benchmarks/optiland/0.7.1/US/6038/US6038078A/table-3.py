"""Projection lens, 10 elements, 1 mm, f/1. Optiland 0.7.1.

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
    (1.5146, 0.0358, 1.5814),  # 1
    (0.4546, 0.1286, 1.497),
    (14.025, 0.0017, None),
    (0.4552, 0.0952, 1.7301),
    (1.9178, 0.2448, None),  # 5
    (97.2744, 0.0221, 1.5471),
    (0.2377, 0.0727, None),
    (0.3109, 0.0385, 1.7618),
    (2.3582, 0.0221, None),
    (2.0852, 0.0193, 1.7128),  # 10
    (0.3063, 0.1173, None),
    (-0.2429, 0.0248, 1.678),
    (0.4491, 0.0859, 1.6204),
    (-0.4456, 0.0689, None),
    (3.0482, 0.087, 1.656),  # 15
    (-0.5046, 0.0017, None),
    (0.7529, 0.067, 1.7025),
    (-7.3116, 0.1661, None),
    (INF, 0.3312, 1.5163),
    (INF, -0.000297, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6038078A/table-3")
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
