"""Endoscope objective, 5 elements, 1 mm, f/4.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (8.2457, 0.4794, 1.88815),  # 1
    (0.9159, 1.1266, None),
    (10.1774, 0.9834, 1.81078),
    (INF, 0.0344, None),
    (INF, 1.6414, 1.77621),  # 5
    (-1.9307, 0.1229, None),
    (4.2535, 1.2661, 1.73234),
    (-1.4731, 0.3811, 1.93429),
    (-6.2573, 1.01, None),
    (INF, 1.69, 1.51825),  # 10
    (INF, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8098441B2/embodiment-3")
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
