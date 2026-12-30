"""Endoscope objective, 3 elements, 1 mm, f/4.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.332, 1.883),  # 1
    (1.0944, 0.8216, None),
    (1.485, 0.8299, 1.834),
    (-4.8373, 0.3734, None),
    (INF, 0.1826, None),  # 5
    (11.1197, 0.5228, 1.816),
    (-2.038, 0.0166, None),
    (INF, 0.5145, 1.52),
    (INF, 0.0249, None),
    (INF, 0.332, 1.52287),  # 10
    (INF, 0.1411, None),
    (INF, 0.8299, 1.51633),
    (INF, -0.050798, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5223982A/embodiment-11")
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
