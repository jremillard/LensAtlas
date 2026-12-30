"""Endoscope objective, 3 elements, 1.539 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.077  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.7692),  # 1
    (1.0, 0.6, None),
    (INF, 0.4, 1.51633),
    (INF, 0.14, None),
    (2.1, 1.3, 1.69895),  # 5
    (-2.1, 0.33, None),
    (INF, 1.6, 1.514),
    (INF, 1.32, None),
    (3.072, 1.68, 1.883),
    (INF, 0.4, 1.61272),  # 10
    (INF, -0.1022716, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6905462B1/example-3")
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
