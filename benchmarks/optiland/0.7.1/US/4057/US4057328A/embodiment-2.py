"""Reproduction lens, 8 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (42.293, 9.072, 1.658),  # 1
    (114.327, 0.941, None),
    (29.087, 8.333, 1.678),
    (54.36, 2.554, 1.75),
    (18.767, 6.384, None),  # 5
    (47.849, 3.226, 1.511),
    (75.093, 8.534, None),
    (-69.216, 3.226, 1.511),
    (-54.054, 5.779, None),
    (-19.838, 2.554, 1.74),  # 10
    (-41.143, 7.728, 1.623),
    (-23.143, 0.269, None),
    (-139.129, 5.107, 1.694),
    (-59.049, 59.047404, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4057328A/embodiment-2")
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
