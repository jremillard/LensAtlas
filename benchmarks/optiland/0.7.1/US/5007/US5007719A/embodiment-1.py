"""Zoom lens, 11 elements, 18.623 to 28.78 mm, f/3.45 to 5.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d9, d13, d22
    1: (1.1, 0.348, 4.192, 3.799809),
    2: (0.507, 4.633, 0.5, 3.799747),
}


def rows(d7, d9, d13, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 0.3, None),  # 1
        (INF, 1.0, 1.51633),
        (INF, 3.5, None),
        (INF, 1.0, 1.51633),
        (INF, 3.2, None),  # 5
        (INF, 1.0, 1.79952),
        (INF, d7, None),
        (10.7948, 3.07, 1.51633),
        (24.0284, d9, None),
        (INF, 7.46, 1.54869),  # 10
        (INF, 1.0, None),
        (-18.3118, 0.8, 1.883),
        (17.2749, d13, None),
        (INF, 2.827, 1.72916),
        (-14.8762, 0.2, None),  # 15
        (37.9947, 2.5, 1.72916),
        (-72.0119, 0.2, None),
        (9.3403, 2.9503, 1.72916),
        (34.9521, 0.97, 1.84666),
        (10.7435, 1.87, None),  # 20
        (INF, 10.5, 1.54869),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5007719A/embodiment-1")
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
print(json.dumps(out))
