"""Camera lens, 6 elements, 8.24 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.41  # no value depends on it

ROWS = [  # radius, thickness, index
    (15.817, 3.51, 1.8),  # 1
    (1013.893, 0.15, None),
    (7.348, 1.67, 1.49739),
    (3.667, 2.59, None),
    (-7.654, 4.99, 1.8),  # 5
    (-32.121, 5.09, None),
    (47.373, 2.5, 1.84666),
    (8.532, 5.09, 1.7063),
    (-11.638, 0.15, None),
    (11.689, 3.5, 1.8),  # 10
    (92.079, 1.0, None),
    (INF, 4.0, 1.5168),
    (INF, 5.690691, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5513046A/embodiment-4")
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
