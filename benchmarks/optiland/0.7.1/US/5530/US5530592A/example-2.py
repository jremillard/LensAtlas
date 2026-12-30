"""Zoom lens, 12 elements, 1 to 12.65 mm, f/1.65 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d15, d25
    1: (0.21, 5.96, 2.91, 0.353609),
    2: (3.61, 2.56, 2.28, 0.985058),
    3: (5.88, 0.29, 2.91, 0.352389),
}


def rows(d5, d11, d15, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (15.833, 0.346, 1.80518),  # 1
        (6.746, 1.5, 1.60311),
        (-38.377, 0.038, None),
        (6.039, 0.73, 1.6968),
        (15.975, d5, None),  # 5
        (7.024, 0.173, 1.883),
        (1.692, 0.786, None),
        (-3.073, 0.153, 1.6968),
        (2.791, 0.192, None),
        (3.248, 0.423, 1.84666),  # 10
        (-36.211, d11, None),
        (INF, 0.288, None),
        (7.387, 0.807, 1.62588),
        (-2.053, 0.173, 1.7725),
        (-13.939, d15, None),  # 15
        (84.254, 0.48, 1.51633),
        (-4.349, 0.028, None),
        (8.629, 0.192, 1.80518),
        (2.482, 0.769, 1.48749),
        (-22.864, 0.028, None),  # 20
        (2.808, 0.538, 1.48749),
        (47.595, 0.769, None),
        (INF, 0.48, 1.51633),
        (INF, 3.461, 1.60342),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5530592A/example-2")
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
