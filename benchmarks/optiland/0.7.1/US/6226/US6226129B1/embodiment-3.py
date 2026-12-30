"""Projection lens, 10 elements, 70 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (71.628, 18.251, 1.834),  # 1
    (1252.6, 8.737, None),
    (-455.89, 2.4, 1.846663),
    (391.48, 0.1, None),
    (36.352, 2.858, 1.804199),  # 5
    (21.368, 13.785, None),
    (1597.3, 12.577, 1.589128),
    (35.524, 20.969, None),
    (443.61, 7.351, 1.696802),
    (-34.199, 0.1, None),  # 10
    (-44.538, 2.4, 1.672701),
    (-201.57, 0.1, None),
    (INF, 26.994, None),
    (-100.09, 2.4, 1.846663),
    (123.95, 12.698, 1.589128),  # 15
    (-56.086, 0.1, None),
    (223.12, 8.179, 1.804199),
    (-138.739, 85.758, None),
    (88.897, 20.0, 1.804199),
    (205.17, 30.507041, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6226129B1/embodiment-3")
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
