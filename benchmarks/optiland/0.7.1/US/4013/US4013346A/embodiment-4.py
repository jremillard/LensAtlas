"""Reproduction lens, 8 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (63.528, 6.74, 1.64),  # 1
    (148.306, 0.674, None),
    (45.92, 7.414, 1.64),
    (100.742, 0.674, None),
    (33.882, 7.414, 1.5927),  # 5
    (65.844, 2.696, 1.8052),
    (48.492, 0.337, None),
    (37.885, 2.696, 1.7618),
    (18.381, 24.938, None),
    (-18.085, 2.696, 1.7618),  # 10
    (-30.695, 0.337, None),
    (-43.975, 7.414, 1.6779),
    (-25.074, 0.202, None),
    (-86.225, 7.414, 1.6779),
    (-43.268, 46.070256, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4013346A/embodiment-4")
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
