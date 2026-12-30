"""Camera lens, 10 elements, 1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.5553, 0.072, 1.53187),  # 1
    (1.2827, 0.0096, None),
    (0.3951, 0.0882, 1.59424),
    (2.0119, 0.0298, 1.53187),
    (0.2572, 0.186, None),  # 5
    (2.4195, 0.072, 1.62508),
    (-0.1898, 0.024, 1.61637),
    (0.4003, 0.0626, 1.62508),
    (36.2323, 0.056, None),
    (-0.3539, 0.04, 1.61685),  # 10
    (-1.7639, 0.104, 1.59424),
    (-0.4231, 0.0842, None),
    (1.761, 0.112, 1.59424),
    (-0.8211, 0.4858, None),
    (-0.5616, 0.0464, 1.51859),  # 15
    (-4.4928, 0.032, None),
    (INF, 0.072, 1.51859),
    (INF, 0.000179, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4206972A/table-3")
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
