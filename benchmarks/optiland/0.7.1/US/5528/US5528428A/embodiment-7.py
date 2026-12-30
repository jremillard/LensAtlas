"""Camera lens, 7 elements, 35 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (11.026, 1.5, 1.57501),  # 1
    (8.859, 3.28, None),
    (14.478, 4.6, 1.84042),
    (-226.717, 1.0, 1.64831),
    (13.585, 4.0, None),  # 5
    (78.289, 2.5, 1.80411),
    (-13.768, 1.0, 1.6727),
    (100.0, 1.15, None),
    (-20.464, 2.95, 1.79668),
    (-10.474, 0.8, None),  # 10
    (-9.468, 1.5, 1.58267),
    (-16.567, 25.07, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5528428A/embodiment-7")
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
