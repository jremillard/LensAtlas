"""Projection lens, 6 elements, 31.9 mm, f/2.8. Optiland 0.7.1.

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
    (14.422, 3.5, 1.67003),  # 1
    (-10.546, 1.2, 1.70154),
    (26.607, 2.3, None),
    (22.937, 1.0, 1.7856),
    (11.777, 9.3, None),  # 5
    (46.005, 4.5, 1.60311),
    (-23.265, 0.5, None),
    (12.504, 4.5, 1.6779),
    (-114.542, 1.5, 1.6815),
    (9.306, 16.69, None),  # 10
    (INF, 3.0, 1.5168),
    (INF, 0.08559498, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4740067A/embodiment-1")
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
