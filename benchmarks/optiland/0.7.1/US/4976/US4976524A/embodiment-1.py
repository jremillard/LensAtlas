"""Endoscope objective, 7 elements, 3.812 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.19  # no value depends on it

ROWS = [  # radius, thickness, index
    (7.001, 0.7, 1.883),  # 1
    (2.166, 3.36, None),
    (-14.805, 3.0, 1.697),
    (5.405, 3.0, 1.6727),
    (-5.405, 0.0, None),  # 5
    (INF, 0.93, None),
    (INF, 0.5, 1.51633),
    (INF, 1.2, None),
    (15.344, 1.4, 1.53256),
    (-3.59, 0.5, 1.84666),  # 10
    (-6.018, 0.1, None),
    (7.054, 1.58, 1.72916),
    (-7.054, 0.5, 1.72825),
    (4.863, 1.48, None),
    (INF, 2.57, 1.54869),  # 15
    (INF, 1.5, 1.51633),
    (INF, 7.718, 1.695),
    (INF, -0.271663, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4976524A/embodiment-1")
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
