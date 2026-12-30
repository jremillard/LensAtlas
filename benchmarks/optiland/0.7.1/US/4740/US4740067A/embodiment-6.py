"""Projection lens, 6 elements, 31.9 mm, f/4. Optiland 0.7.1.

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
    (15.157, 3.49, 1.6779),  # 1
    (-7.968, 1.19, 1.7106),
    (60.317, 2.28, None),
    (48.695, 1.0, 1.7856),
    (14.551, 7.0, None),  # 5
    (653.048, 3.9, 1.61762),
    (-25.236, 0.5, None),
    (18.4, 4.5, 1.6779),
    (-35.247, 3.0, None),
    (-22.388, 1.5, 1.6815),  # 10
    (17.113, 11.0, None),
    (INF, 3.0, 1.5168),
    (INF, 1.187869, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4740067A/embodiment-6")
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
