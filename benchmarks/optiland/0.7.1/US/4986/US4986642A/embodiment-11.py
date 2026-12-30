"""Endoscope objective, 7 elements, 1 mm, f/6.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.0989, 1.883),  # 1
    (0.3198, 0.1369, None),
    (0.7682, 0.0989, 1.72825),
    (11.9171, 0.0198, None),
    (INF, 0.0989, 1.72825),  # 5
    (-0.5935, 0.0989, 1.72916),
    (INF, 0.1697, None),
    (INF, 0.0198, None),
    (0.731, 0.1978, 1.51633),
    (-0.6141, 0.0198, None),  # 10
    (2.6598, 0.1385, 1.51633),
    (-0.6012, 0.0893, None),
    (-0.3604, 0.1187, 1.84666),
    (-1.1869, 0.0791, None),
    (INF, 0.5935, 1.51633),  # 15
    (INF, 1.6815, 1.68893),
    (INF, 0.2967, 1.51633),
    (INF, -0.186758, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4986642A/embodiment-11")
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
