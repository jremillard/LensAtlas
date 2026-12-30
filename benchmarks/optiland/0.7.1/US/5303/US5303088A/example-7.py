"""Camera lens, 8 elements, 78.93 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (110.66, 3.5, 1.713),  # 1
    (48.636, 5.97, None),
    (82.367, 10.48, 1.51742),
    (-189.661, 0.18, None),
    (140.095, 2.5, 1.7725),  # 5
    (23.552, 7.55, 1.80518),
    (31.533, 41.81, None),
    (INF, 18.23, None),
    (51.71, 7.0, 1.51633),
    (88.486, 11.85, None),  # 10
    (-239.017, 2.5, 1.834),
    (56.551, 12.29, 1.51633),
    (-59.084, 0.2, None),
    (198.283, 7.96, 1.51633),
    (-88.221, 186.084966, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5303088A/example-7")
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
