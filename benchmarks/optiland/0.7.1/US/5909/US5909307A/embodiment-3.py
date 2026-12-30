"""Infrared lens, 4 elements, 22.1 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 4.0  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (29.6273, 1.63704, 3.4289),  # 1
    (20.54536, 15.74517, None),
    (55.30329, 3.92889, 3.4289),
    (183.22619, 9.59749, None),
    (INF, 11.45926, None),  # 5
    (53.34184, 1.63704, 4.0255),
    (29.04873, 1.96444, None),
    (46.74973, 4.09259, 3.4289),
    (-132.10676, 5.61424, None),
    (INF, 3.0, 3.4289),  # 10
    (INF, 3.2, None),
    (INF, 15.65747, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5909307A/embodiment-3")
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
