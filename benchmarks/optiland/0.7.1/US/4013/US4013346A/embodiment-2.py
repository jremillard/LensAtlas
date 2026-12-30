"""Reproduction lens, 7 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (70.383, 7.956, 1.6425),  # 1
    (395.198, 0.663, None),
    (35.957, 7.956, 1.6425),
    (97.094, 0.663, None),
    (34.568, 5.039, 1.64),  # 5
    (58.613, 1.459, None),
    (66.297, 2.519, 1.834),
    (19.044, 22.542, None),
    (-18.096, 2.519, 1.7552),
    (-31.347, 0.332, None),  # 10
    (-47.462, 6.299, 1.651),
    (-26.394, 0.398, None),
    (-66.443, 7.558, 1.651),
    (-34.809, 49.720573, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4013346A/embodiment-2")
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
