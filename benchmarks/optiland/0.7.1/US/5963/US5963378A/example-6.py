"""Zoom lens, 13 elements, 1 to 10 mm, f/1.65 to 2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d19, d27
    1: (0.15, 4.67, 2.38, 0.672698),
    2: (3.67, 1.16, 1.78, 1.251908),
    3: (4.66, 0.17, 2.38, 0.562935),
}


def rows(d5, d13, d19, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (10.434, 0.2, 1.84666),  # 1
        (5.187, 0.83, 1.603112),
        (-33.724, 0.03, None),
        (4.111, 0.47, 1.721995),
        (7.644, d5, None),  # 5
        (5.489, 0.1, 1.882997),
        (1.156, 0.52, None),
        (-2.623, 0.1, 1.882997),
        (7.551, 0.12, None),
        (3.512, 0.42, 1.84666),  # 10
        (-3.829, 0.04, None),
        (-3.023, 0.1, 1.772499),
        (-5.204, d13, None),
        (INF, 0.33, None),
        (14.873, 0.13, 1.603112),  # 15
        (2.725, 0.5, None),
        (3.742, 0.92, 1.60342),
        (-3.099, 0.15, 1.834807),
        (-4.747, d19, None),
        (10.079, 0.15, 1.84666),  # 20
        (2.618, 0.75, 1.48749),
        (-7.647, 0.02, None),
        (3.948, 0.62, 1.51633),
        (-6.353, 0.67, None),
        (INF, 0.42, 1.51633),  # 25
        (INF, 4.0, 1.60342),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5963378A/example-6")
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
