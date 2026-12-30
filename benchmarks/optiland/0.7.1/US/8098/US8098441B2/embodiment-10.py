"""Endoscope objective, 5 elements, 1 mm, f/6.48. Optiland 0.7.1.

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
    (7.8275, 0.4551, 1.88815),  # 1
    (0.7076, 0.5327, None),
    (10.2259, 0.9734, 1.88815),
    (INF, 0.105, None),
    (11.7457, 1.3614, 1.74706),  # 5
    (-1.5076, 0.1167, None),
    (4.3255, 1.2019, 1.73234),
    (-1.1669, 0.3618, 1.93429),
    (-5.4787, 0.98, None),
    (INF, 1.5889, 1.51825),  # 10
    (INF, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8098441B2/embodiment-10")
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
