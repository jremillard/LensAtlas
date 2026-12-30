"""Telephoto lens, 14 elements, 296.99 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (159.069, 7.25, 1.48749),  # 1
    (-1234.289, 21.66, None),
    (81.413, 12.5, 1.43875),
    (-204.639, 0.5, None),
    (-235.149, 2.0, 1.7859),  # 5
    (833.104, 27.88, None),
    (61.034, 2.0, 1.71999),
    (35.478, 8.53, 1.43875),
    (205.759, 10.0, None),
    (INF, 6.0, None),  # 10
    (343.549, 3.0, 1.92286),
    (-135.982, 0.5, None),
    (-106.323, 1.1, 1.69895),
    (56.725, 29.21, None),
    (INF, 1.0, None),  # 15
    (81.892, 1.0, 1.85026),
    (33.821, 4.29, 1.48749),
    (-74.649, 2.25, None),
    (-88.206, 1.0, 1.497),
    (110.546, 2.3, None),  # 20
    (-107.075, 2.6, 1.84666),
    (-38.63, 3.0, None),
    (-43.284, 1.5, 1.7725),
    (48.41, 5.0, None),
    (53.727, 1.0, 1.84666),  # 25
    (33.3, 7.0, 1.72047),
    (-105.115, 65.311238, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9400371B2/example-5")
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
