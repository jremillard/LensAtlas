"""Reproduction lens, 7 elements, 100 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (29.435, 12.44, 1.74435),  # 1
    (-239.78, 1.28, 1.61673),
    (24.313, 0.92, None),
    (36.728, 1.28, 1.48915),
    (13.424, 5.1, 1.4572),  # 5
    (62.766, 7.65, None),
    (-47.246, 6.72, 1.49845),
    (-21.743, 0.5, None),
    (-18.861, 3.81, 1.61673),
    (158.612, 14.05, 1.79196),  # 10
    (-39.995, 89.85, None),
    (INF, 1.0, 1.51825),
    (INF, -0.02444968, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5121257A/embodiment-1")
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
