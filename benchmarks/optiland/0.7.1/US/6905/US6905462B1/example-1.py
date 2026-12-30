"""Camera lens, 4 elements, 7.316 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.37  # no value depends on it

ROWS = [  # radius, thickness, index
    (24.0, 1.6, 1.7692),  # 1
    (5.0, 9.85, None),
    (7.0, 3.2, 1.43875),
    (-11.0, 0.33, None),
    (7.0, 3.006, 1.51633),  # 5
    (-14.0, 1.988, 1.883),
    (16.0, 1.2, None),
    (INF, 0.913, 1.744),
    (INF, 1.615, 1.51633),
    (INF, 1.254, 1.744),  # 10
    (INF, 0.926, 1.744),
    (INF, 0.5, None),
    (INF, 0.7, 1.51633),
    (INF, 4.805594, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6905462B1/example-1")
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
