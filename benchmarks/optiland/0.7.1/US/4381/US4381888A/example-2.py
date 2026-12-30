"""Wide-angle lens, 13 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (4.7267, 0.2859, 1.65844),  # 1
    (9.4579, 0.0057, None),
    (1.7204, 0.0857, 1.713),
    (0.8059, 0.3409, None),
    (2.2325, 0.0686, 1.7725),  # 5
    (0.8596, 0.2231, None),
    (4.852, 0.1429, 1.6825),
    (-4.1846, 0.0743, None),
    (1.692, 0.0571, 1.7725),
    (0.6736, 0.1781, None),  # 10
    (2.0083, 0.2287, 1.69895),
    (-2.5651, 0.6362, 1.58921),
    (-0.8941, 0.1142, None),
    (8.63, 0.4174, 1.51633),
    (-0.9149, 0.0571, 1.7552),  # 15
    (4.8257, 0.0457, None),
    (-2.7075, 0.1372, 1.51633),
    (-1.2062, 0.0057, None),
    (-1.9853, 0.0571, 1.8061),
    (1.6297, 0.3545, 1.51633),  # 20
    (-1.0958, 0.0057, None),
    (-58.306, 0.1887, 1.7725),
    (-2.0181, 2.108768, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4381888A/example-2")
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
