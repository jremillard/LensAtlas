"""Camera lens, 12 elements, 235 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (123.961, 12.8, 1.4952),  # 1
    (-293.44, 0.3, None),
    (82.779, 11.6, 1.4952),
    (-12010.57, 2.0, None),
    (-758.841, 3.0, 1.6815),  # 5
    (114.098, 62.4, None),
    (-115.653, 2.0, 1.65446),
    (-162.407, 1.1, None),
    (78.744, 3.2, 1.60311),
    (224.305, 2.4, None),  # 10
    (-61349.691, 5.2, 1.71736),
    (-55.995, 1.5, 1.60311),
    (212.138, 2.5, None),
    (-146.785, 1.4, 1.67),
    (57.112, 2.0, None),  # 15
    (42.232, 1.5, 1.5834),
    (51.98, 2.0, None),
    (60.556, 2.0, 1.5834),
    (44.969, 15.399, None),
    (INF, 1.2, None),  # 20
    (293.167, 5.6, 1.60311),
    (-33.317, 1.3, 1.65446),
    (-65.959, 24.6, None),
    (INF, 1.5, 1.5168),
    (INF, 57.382982, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6512633B2/embodiment-12")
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
