"""Endoscope objective, 4 elements, 0.60956 mm, f/3.338. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.03  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.2, 1.95),  # 1
    (0.4918, 0.284, None),
    (INF, 0.62, 1.514),
    (INF, 0.067, None),
    (1.6264, 0.8858, 1.7725),  # 5
    (-1.2395, 0.03, None),
    (INF, 0.06, None),
    (1.1794, 0.7424, 1.51633),
    (-0.7151, 0.2064, 1.84666),
    (-6.7749, 0.3808, None),  # 10
    (INF, 0.4, 1.51633),
    (INF, 0.01, 1.51),
    (INF, 0.4, 1.52),
    (INF, 0.034, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6558316B2/embodiment-3")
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
