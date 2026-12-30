"""Zoom lens, 12 elements, 103 to 290.28 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d13, d16, d21
    1: (3.0, 24.08, 0.59, 28.86, 41.015438),
    2: (27.5, 14.26, 10.42, 19.7, 50.174515),
    3: (53.0, 3.62, 21.06, 1.19, 68.63319),
}


def rows(d5, d9, d13, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (81.21, 2.7, 1.80518),  # 1
        (54.67, 8.5, 1.51633),
        (-512.46, 0.2, None),
        (83.0, 3.8, 1.48749),
        (205.0, d5, None),  # 5
        (-56.34, 1.3, 1.804),
        (32.37, 2.9, None),
        (41.26, 3.6, 1.72825),
        (-159.98, d9, None),
        (-1407.79, 1.6, 1.84666),  # 10
        (78.12, 2.63, None),
        (85.28, 5.5, 1.54739),
        (-34.65, d13, None),
        (46.4, 6.2, 1.48749),
        (-34.56, 1.4, 1.834),  # 15
        (-77.43, d16, None),
        (-2701.89, 1.0, 1.83481),
        (32.85, 1.15, None),
        (-269.56, 2.5, 1.76182),
        (-24.14, 1.0, 1.804),  # 20
        (-800.0, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5042927A/example-6")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
