"""Camera lens, 5 elements, 6.84 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.34  # no value depends on it

ROWS = [  # radius, thickness, index
    (13.43, 1.75, 1.7725),  # 1
    (6.49, 7.23, None),
    (-12.19, 3.68, 1.58215),
    (-9.51, 10.06, None),
    (INF, 1.75, None),  # 5
    (6.42, 2.6, 1.7725),
    (-10.05, 0.6, None),
    (-5.89, 1.5, 1.72825),
    (5.89, 0.7, None),
    (30.92, 1.86, 1.65113),  # 10
    (-6.56, 1.05, None),
    (INF, 3.56, 1.5443),
    (INF, 3.0, None),
    (INF, 0.76, 1.53338),
    (INF, 1.280378, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5703726A/example-1")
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
