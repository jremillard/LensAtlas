"""Endoscope objective, 4 elements, 1 mm, f/5.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.5774, 1.883),  # 1
    (1.2959, 0.9238, None),
    (INF, 0.5774, 1.51633),
    (INF, 0.0577, None),
    (INF, 3.3446, 1.883),  # 5
    (INF, 0.0, None),
    (INF, 0.1877, None),
    (4.206, 1.282, 1.7725),
    (-4.206, 0.0866, None),
    (INF, 0.8661, 1.521),  # 10
    (INF, 0.1155, None),
    (2.2312, 1.657, 1.58913),
    (-1.493, 0.433, 1.92286),
    (-25.0484, 0.6461, None),
    (INF, 0.5774, 1.51633),  # 15
    (INF, 0.0144, 1.513),
    (INF, 0.5774, 1.61062),
    (INF, -0.046964, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9775494B2/example-3")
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
