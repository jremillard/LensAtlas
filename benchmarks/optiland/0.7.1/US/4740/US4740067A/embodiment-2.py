"""Projection lens, 6 elements, 32.4 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (13.652, 3.548, 1.67003),  # 1
    (-9.605, 1.214, 1.70154),
    (21.472, 2.322, None),
    (20.56, 1.012, 1.7856),
    (11.207, 9.958, None),  # 5
    (34.761, 3.5, 1.60311),
    (-23.823, 1.012, None),
    (13.853, 5.5, 1.65844),
    (-28.684, 1.215, 1.6815),
    (9.859, 13.162, None),  # 10
    (INF, 3.0, 1.5168),
    (INF, 3.46181, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4740067A/embodiment-2")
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
