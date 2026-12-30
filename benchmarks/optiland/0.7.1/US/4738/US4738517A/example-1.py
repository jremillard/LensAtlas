"""Copying lens, 8 elements, 100 mm, f/10. Optiland 0.7.1.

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
    (20.546, 4.847, 1.741),  # 1
    (26.047, 0.183, None),
    (16.447, 2.001, 1.69895),
    (13.48, 5.879, None),
    (87.291, 2.046, 1.47069),  # 5
    (-95.836, 2.708, 1.62374),
    (302.589, 2.752, None),
    (INF, 2.752, None),
    (-302.589, 2.708, 1.62374),
    (95.836, 2.046, 1.47069),  # 10
    (-87.291, 5.879, None),
    (-13.48, 2.001, 1.69895),
    (-16.447, 0.183, None),
    (-26.047, 4.847, 1.741),
    (-20.546, 178.165748, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4738517A/example-1")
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
