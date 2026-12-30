"""Endoscope objective, 3 elements, 1 mm, f/4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3284, 1.883),  # 1
    (1.0635, 0.8128, None),
    (1.7391, 0.821, 1.883),
    (-7.8275, 0.4105, None),
    (INF, 0.0246, None),  # 5
    (6.226, 0.5114, 1.72916),
    (-1.7509, 0.0162, None),
    (INF, 0.509, 1.52),
    (INF, 0.0246, None),
    (INF, 0.3284, 1.52287),  # 10
    (INF, 0.3801, None),
    (INF, 0.821, 1.51633),
    (INF, -0.053918, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5223982A/embodiment-9")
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
