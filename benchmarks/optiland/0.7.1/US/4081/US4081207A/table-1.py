"""Infrared Petzval lens with rotating prisms, 3 inch, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 3.5  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (127.0, 8.89, 2.436),  # 1
    (314.6806, 3.81, None),
    (-285.75, 3.81, 2.436),
    (-462.788, 2.54, None),
    (INF, 47.498, 1.412),  # 5
    (INF, 14.224, None),
    (INF, 53.848, 1.412),
    (INF, 2.54, None),
    (45.4025, 5.08, 2.436),
    (96.52, 2.54, None),  # 10
    (3175.0, 2.54, 2.436),
    (1541.4625, 27.97081, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4081207A/table-1")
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
