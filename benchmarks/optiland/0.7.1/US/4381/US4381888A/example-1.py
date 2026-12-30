"""Wide-angle lens, 13 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.1376, 0.2628, 1.58913),  # 1
    (3.9718, 0.0057, None),
    (1.4701, 0.0857, 1.8061),
    (0.697, 0.2943, None),
    (1.6192, 0.0685, 1.79952),  # 5
    (0.7007, 0.2246, None),
    (8.0445, 0.1371, 1.58913),
    (-2.9543, 0.0744, None),
    (3.6069, 0.0571, 1.7725),
    (0.7194, 0.1363, None),  # 10
    (1.4963, 0.1714, 1.80518),
    (-1.9753, 0.4726, 1.51633),
    (-0.7925, 0.1143, None),
    (-9.4189, 0.4468, 1.51633),
    (-0.7249, 0.0571, 1.7552),  # 15
    (9.9349, 0.0485, None),
    (-3.3072, 0.1485, 1.51633),
    (-1.0001, 0.0057, None),
    (-2.5532, 0.0571, 1.883),
    (1.5645, 0.4114, 1.51633),  # 20
    (-1.1703, 0.0057, None),
    (31.5042, 0.2114, 1.7725),
    (-2.216, 2.085732, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4381888A/example-1")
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
