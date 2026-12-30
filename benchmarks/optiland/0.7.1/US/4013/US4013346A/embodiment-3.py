"""Reproduction lens, 8 elements, 100 mm, f/3.5. Optiland 0.7.1.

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
    (48.639, 7.216, 1.6516),  # 1
    (91.418, 0.656, None),
    (48.988, 7.216, 1.6516),
    (81.826, 0.656, None),
    (37.383, 6.56, 1.6516),  # 5
    (63.002, 0.787, None),
    (38.089, 2.624, 1.834),
    (20.538, 24.272, None),
    (-16.893, 2.624, 1.74),
    (-58.531, 5.248, 1.67),  # 10
    (-28.444, 0.328, None),
    (-52.325, 5.248, 1.6935),
    (-29.557, 0.328, None),
    (-76.464, 6.56, 1.6935),
    (-43.464, 55.055885, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4013346A/embodiment-3")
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
