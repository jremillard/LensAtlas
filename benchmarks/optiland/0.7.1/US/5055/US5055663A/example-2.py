"""Laser scanning lens, 6 elements, 151.048 mm, f/5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.488  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-65.34, 13.0, 1.52177),  # 1
    (-121.192, 13.827, None),
    (-110.436, 25.544, 1.80593),
    (-104.556, 1.5, None),
    (-377.192, 19.879, 1.80593),  # 5
    (-182.574, 1.5, None),
    (877.192, 19.754, 1.80593),
    (-571.536, 1.5, None),
    (209.881, 35.0, 1.80593),
    (343.339, 1.5, None),  # 10
    (166.824, 40.0, 1.80593),
    (120.312, 125.021882, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5055663A/example-2")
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
