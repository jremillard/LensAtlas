"""Viewfinder eyepiece for a single-lens reflex camera, 71 mm, 2 lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 1.2, 1.49108),  # 1
    (INF, 2.25, None),
    (INF, 92.797, 1.5168),
    (INF, 0.1, None),
    (17.465, 1.0, 1.80518),  # 5
    (11.918, 3.4, None),
    (13.739, 4.7, 1.80411),
    (27.675, 6.8, None),
    (INF, 1.0, 1.52216),
    (INF, 20.8, None),  # 10
    (INF, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6424468B1/embodiment-2")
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
out["dioptre"] = None  # this program cannot calculate it
print(json.dumps(out))
