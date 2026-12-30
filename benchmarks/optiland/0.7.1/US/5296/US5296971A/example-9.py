"""Endoscope objective, 4 elements, 1 mm, f/3.63. Optiland 0.7.1.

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
    (INF, 0.329, 1.883),  # 1
    (0.5795, 0.3629, None),
    (2.8246, 1.0822, 1.72915),
    (-1.059, 0.0866, None),
    (INF, 0.3463, 1.52287),  # 5
    (INF, 0.026, None),
    (INF, 0.5368, 1.52),
    (INF, 0.8715, None),
    (2.8312, 0.8225, 1.6968),
    (-1.0375, 0.2071, 1.84666),  # 10
    (-2.6812, 0.0866, None),
    (INF, 0.3463, 1.52287),
    (INF, 0.3154, None),
    (INF, 0.8658, 1.51633),
    (INF, -0.087798, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5296971A/example-9")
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
