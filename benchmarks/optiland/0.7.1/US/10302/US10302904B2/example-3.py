"""Miniature camera lens, 6 elements, 4.874 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.6967, 0.7664, 1.546),  # 1
    (9.3957, 0.1052, None),
    (-17.4231, 0.2307, 1.667),
    (7.0505, 0.1466, None),
    (4.3247, 0.3351, 1.656),  # 5
    (5.8699, 0.3023, None),
    (-28.9448, 0.457, 1.546),
    (-22.876, 0.4661, None),
    (104.5584, 0.6603, 1.656),
    (12.1587, 0.1362, None),  # 10
    (2.4, 0.8006, 1.536),
    (1.8708, 0.21, None),
    (INF, 0.21, 1.518),
    (INF, 0.7957, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10302904B2/example-3")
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
